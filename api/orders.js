const stripe = require('stripe')(process.env.STRIPE_SECRET_KEY);

module.exports = async (req, res) => {
    // Enable CORS
    res.setHeader('Access-Control-Allow-Credentials', true);
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Access-Control-Allow-Methods', 'GET,OPTIONS');
    res.setHeader(
        'Access-Control-Allow-Headers',
        'X-CSRF-Token, X-Requested-With, Accept, Accept-Version, Content-Length, Content-MD5, Content-Type, Date, X-Api-Version, Authorization'
    );

    if (req.method === 'OPTIONS') {
        res.status(200).end();
        return;
    }

    // Simple Password Authentication
    const authHeader = req.headers['authorization'];
    const adminPass = process.env.ADMIN_PASSWORD;

    if (!adminPass) {
        console.error("ADMIN_PASSWORD is not set in Vercel!");
        return res.status(500).json({ success: false, error: 'Server misconfiguration' });
    }

    if (!authHeader || authHeader !== `Bearer ${adminPass}`) {
        return res.status(401).json({ success: false, error: 'Unauthorized' });
    }

    try {
        const sessions = await stripe.checkout.sessions.list({
            limit: 20,
            expand: ['data.line_items']
        });

        const orders = sessions.data
            .filter(session => session.payment_status === 'paid')
            .map(session => {
                let items = [];
                if (session.line_items && session.line_items.data) {
                    items = session.line_items.data.map(item => `${item.quantity}x ${item.description}`);
                }
                const itemString = items.length > 0 ? items.join('<br>') : 'Unknown Item';

                return {
                    id: session.id,
                    amount: (session.amount_total / 100).toFixed(2),
                    currency: session.currency.toUpperCase(),
                    created: new Date(session.created * 1000).toLocaleString(),
                    description: itemString,
                    customer_email: session.customer_details?.email || 'N/A',
                    customer_name: session.customer_details?.name || 'N/A',
                    shipping: session.shipping_details ? {
                        name: session.shipping_details.name,
                        address: session.shipping_details.address,
                        phone: session.customer_details?.phone || 'N/A'
                    } : null,
                    receipt_url: '#' 
                };
            });

        res.status(200).json({ success: true, orders });
    } catch (error) {
        console.error('Stripe Error:', error);
        res.status(500).json({ success: false, error: error.message });
    }
};