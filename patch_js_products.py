import re

with open('commercialchillers/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

products_to_add = """
  'bim40': {
    name: 'Blizzard BIM40 Ice Maker',
    subtitle: 'Integral Ice Maker (40kg)',
    img: 'images/bim40.jpg',
    variants: [
      { name: 'BIM40 - Air Cooled', price: '£778' }
    ],
    specs: [
      ['Type', 'Undercounter Ice Maker'],
      ['Production', '40kg per 24hrs'],
      ['Storage Bin', '15kg insulated bin'],
      ['Ice Type', 'Cubed'],
      ['Refrigerant', 'R290'],
      ['Dimensions', '500mm (W) x 580mm (D) x 800mm (H)']
    ],
    accessories: [
      { name: 'Removal of old system', price: '200' },
      { name: 'Water Filter Kit', price: '120' }
    ]
  },
  'bim160': {
    name: 'Blizzard BIM160 Ice Maker',
    subtitle: 'Modular Ice Maker (159kg)',
    img: 'images/bim160.jpg',
    variants: [
      { name: 'BIM160 - Air Cooled', price: '£2,298' }
    ],
    specs: [
      ['Type', 'Modular Ice Maker with Bin'],
      ['Production', '159kg per 24hrs'],
      ['Storage Bin', '125kg capacity bin included'],
      ['Ice Type', 'Cubed'],
      ['Refrigerant', 'R290'],
      ['Dimensions', '760mm (W) x 820mm (D) x 1670mm (H) - including bin']
    ],
    accessories: [
      { name: 'Removal of old system', price: '200' },
      { name: 'Water Filter Kit', price: '120' }
    ]
  },
  'bim230': {
    name: 'Blizzard BIM230 Ice Maker',
    subtitle: 'High Capacity Ice Maker (227kg)',
    img: 'images/bim230.jpg',
    variants: [
      { name: 'BIM230 - Air Cooled', price: '£2,742' }
    ],
    specs: [
      ['Type', 'Modular Ice Maker with Bin'],
      ['Production', '227kg per 24hrs'],
      ['Storage Bin', '175kg capacity bin included'],
      ['Ice Type', 'Cubed'],
      ['Refrigerant', 'R290'],
      ['Dimensions', '760mm (W) x 820mm (D) x 1670mm (H) - including bin']
    ],
    accessories: [
      { name: 'Removal of old system', price: '200' },
      { name: 'Water Filter Kit', price: '120' }
    ]
  },
"""

# Find the end of const products = {
# We can just insert it at the beginning of the dictionary.
if "'bim40':" not in content:
    content = content.replace("const products = {", "const products = {\n" + products_to_add)

    with open('commercialchillers/index.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Patched.")
else:
    print("Already there.")
