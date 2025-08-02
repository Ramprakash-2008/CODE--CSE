import re
from xml.etree.ElementTree import Element, SubElement, tostring
from xml.dom.minidom import parseString

def prettify(elem):
    rough = tostring(elem, 'utf-8')
    return parseString(rough).toprettyxml(indent="  ")

def create_item_with_pg(tag, line):
    """Creates an item tag and wraps last word in <pg> with inline formatting"""
    item = Element(tag)
    parts = line.strip().rsplit(maxsplit=1)
    if len(parts) == 2:
        text_part, pg_part = parts
        item.text = text_part + " "
        pg = SubElement(item, "pg")
        pg.text = pg_part
    else:
        item.text = line
    return item

# Read the  
with open("inpu.xml", "r", encoding="utf-8") as f:
    content = f.read()

# Extract sections
front = re.search(r"<front>(.*?)</front>", content, re.DOTALL).group(1).strip()
main = re.search(r"<main>(.*?)</main>", content, re.DOTALL).group(1).strip()
back = re.search(r"<back>(.*?)</back>", content, re.DOTALL).group(1).strip()

root = Element("root")

# ---------- FRONT ----------
front_tag = SubElement(root, "front")
list_f = SubElement(front_tag, "list")
list1_f = SubElement(list_f, "list1")

for line in front.splitlines():
    line = line.strip()
    if not line:
        continue
    item = create_item_with_pg("item1", line)
    list1_f.append(item)

# ---------- MAIN ----------
main_tag = SubElement(root, "main")
list_main = SubElement(main_tag, "list")
list1_main = SubElement(list_main, "list1")
parent_stack = [list1_main]

for line in main.splitlines():
    line = line.strip()
    if not line:
        continue

    match = re.match(r"^(\d+(\.\d+)*)(.*)", line)
    if not match:
        continue

    number = match.group(1)
    rest = match.group(3).strip()
    level = number.count('.') + 1
    item_tag = f"item{level}"
    list_tag = f"list{level}"

    # Adjust stack
    while len(parent_stack) < level:
        new_list = SubElement(parent_stack[-1], list_tag)
        parent_stack.append(new_list)
    while len(parent_stack) > level:
        parent_stack.pop()

    # Create item and inline format
    item = SubElement(parent_stack[-1], item_tag)
    enum = SubElement(item, "enumerator")
    enum.text = number

    parts = rest.rsplit(maxsplit=1)
    if len(parts) == 2:
        enum.tail = " " + parts[0] + " "
        pg = SubElement(item, "pg")
        pg.text = parts[1]
    else:
        enum.tail = " " + rest

# ---------- BACK ----------
back_tag = SubElement(root, "back")
list_b = SubElement(back_tag, "list")
list1_b = SubElement(list_b, "list1")

for line in back.splitlines():
    line = line.strip()
    if not line:
        continue
    item = create_item_with_pg("item1", line)
    list1_b.append(item)

# ---------- SAVE ----------
with open("output_generated.xml", "w", encoding="utf-8") as out_file:
    out_file.write(prettify(root))

print("✅ Final output generated: output_generated.xml")
