import re
from xml.dom.minidom import Document

def create_pg_element(doc, text):
    parts = text.rsplit(" ", 1)
    p = doc.createElement("p")
    if len(parts) == 2:
        p.appendChild(doc.createTextNode(parts[0] + " "))
        pg = doc.createElement("pg")
        pg.appendChild(doc.createTextNode(parts[1]))
        p.appendChild(pg)
    else:
        p.appendChild(doc.createTextNode(text))
    return p

def build_front_or_back(doc, tag_name, lines):
    section = doc.createElement(tag_name)
    list_tag = doc.createElement("list")
    list1 = doc.createElement("list1")
    for line in lines:
        line = line.strip()
        if line:
            item = doc.createElement("item1")
            item.appendChild(create_pg_element(doc, line))
            list1.appendChild(item)
    list_tag.appendChild(list1)
    section.appendChild(list_tag)
    return section

def build_main(doc, lines):
    main = doc.createElement("main")
    list_tag = doc.createElement("list")
    list1 = doc.createElement("list1")
    stack = [(0, list1)]

    for line in lines:
        parts = line.strip().split()
        if not parts:
            continue
        enum = parts[0]
        level = enum.count('.') + 1 if '.' in enum else 1
        pg = parts[-1]
        text_content = " ".join(parts[1:-1])

        item = doc.createElement(f"item{level}")
        p = doc.createElement("p")
        enumerator = doc.createElement("enumerator")
        enumerator.appendChild(doc.createTextNode(enum))
        p.appendChild(enumerator)
        p.appendChild(doc.createTextNode(" " + text_content + " "))
        pg_tag = doc.createElement("pg")
        pg_tag.appendChild(doc.createTextNode(pg))
        p.appendChild(pg_tag)
        item.appendChild(p)

        while stack and stack[-1][0] >= level:
            stack.pop()

        parent = stack[-1][1]
        if level > 1:
            listN = None
            for child in parent.childNodes:
                if child.nodeType == child.ELEMENT_NODE and child.tagName == f"list{level}":
                    listN = child
                    break
            if not listN:
                listN = doc.createElement(f"list{level}")
                parent.appendChild(listN)
            listN.appendChild(item)
            stack.append((level, item))
        else:
            parent.appendChild(item)
            stack.append((level, item))

    list_tag.appendChild(list1)
    main.appendChild(list_tag)
    return main

# --- MAIN EXECUTION ---

# Read and parse the input.xml file
with open("inpu.xml", "r", encoding="cp1252") as file:
    content = file.read()

front = re.search(r"<front>(.*?)</front>", content, re.DOTALL).group(1).strip().split("\n")
main = re.search(r"<main>(.*?)</main>", content, re.DOTALL).group(1).strip().split("\n")
back = re.search(r"<back>(.*?)</back>", content, re.DOTALL).group(1).strip().split("\n")

# Build the full document with a root tag
doc = Document()
root = doc.createElement("root")
doc.appendChild(root)

root.appendChild(build_front_or_back(doc, "front", front))
root.appendChild(build_main(doc, main))
root.appendChild(build_front_or_back(doc, "back", back))

# Pretty-print and flatten item lines
pretty = doc.toprettyxml(indent="  ")
lines = pretty.splitlines()
final_lines = []
temp_line = ""
inside_item = False

for line in lines:
    if "<item" in line and not inside_item:
        temp_line = line.strip()
        inside_item = True
    elif "</item" in line and inside_item:
        temp_line += line.strip()
        final_lines.append(temp_line)
        inside_item = False
    elif inside_item:
        temp_line += line.strip()
    else:
        final_lines.append(line)

# Save the modified output
with open("output.xml", "w", encoding="cp1252") as f:
    f.write("\n".join(final_lines))

print("output.xml file saved successfully.")
