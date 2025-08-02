import tkinter as tk
from tkinter import filedialog, messagebox
from lxml import etree
import re
import os

# ID generator
counters = {"item1": 0, "item2": 0, "item3": 0, "item4": 0, "itemN": 0, "list4": 0, "listN": 0}
def generate_id(key):
    counters[key] += 1
    return f"{key}-{counters[key]}"

def process_xml(file_path):
    global counters
    counters = {key: 0 for key in counters}

    parser = etree.XMLParser(recover=True)
    tree = etree.parse(file_path, parser)
    root_input = tree.getroot()

    textMatter = etree.Element("textMatter", id="auto-generated-toc")
    p = etree.SubElement(textMatter, "p")
    list_elem = etree.SubElement(p, "list", {"class": "contents"})
    list1 = etree.SubElement(list_elem, "list1", id="auto-list1-1", listType="unstructured")

    # Front Matter
    front_item1 = etree.SubElement(list1, "item1", id=generate_id("item1"), role="frontMatter")
    front_list2 = etree.SubElement(front_item1, "list2", id="auto-list2-1", listType="unstructured")
    for front in root_input.findall("front"):
        lines = (front.text or '').strip().splitlines()
        for line in lines:
            parts = line.strip().rsplit(" ", 1)
            if len(parts) == 2:
                title, page = parts
                item2 = etree.SubElement(front_list2, "item2", id=generate_id("item2"))
                p_elem = etree.SubElement(item2, "p")
                xg1 = etree.SubElement(p_elem, "xrefGrp")
                etree.SubElement(xg1, "xref", ref=f"auto-front-{title.lower().replace(' ', '-')}").text = f"<i>{title}</i>"
                xg2 = etree.SubElement(p_elem, "xrefGrp")
                pn = etree.SubElement(xg2, "pageNum", pageId=page)
                etree.SubElement(pn, "xref", ref=f"auto-front-milestone-{page}").text = page

    # Main Text
    main_item1 = etree.SubElement(list1, "item1", id=generate_id("item1"), role="mainText")
    main_list2 = etree.SubElement(main_item1, "list2", id="auto-list2-2", listType="unstructured")
    item2_main = etree.SubElement(main_list2, "item2", id=generate_id("item2"))
    list3 = etree.SubElement(item2_main, "list3", id="auto-list3-1", listType="structured")

    def insert_item(level, number, title, page, parents):
        p_elem = etree.Element("p")
        etree.SubElement(p_elem, "enumerator").text = number
        xg1 = etree.SubElement(p_elem, "xrefGrp")
        etree.SubElement(xg1, "xref", ref=f"auto-chap-ref-{number}").text = title.strip()
        xg2 = etree.SubElement(p_elem, "xrefGrp")
        pn = etree.SubElement(xg2, "pageNum", pageId=page)
        etree.SubElement(pn, "xref", ref=f"auto-chap-milestone-{page}").text = page

        if level == 1:
            item = etree.SubElement(parents[0], "item3", id=generate_id("item3"))
            item.append(p_elem)
            parents[1:] = [None, None]
            parents[0] = item
        elif level == 2:
            if parents[1] is None:
                parents[1] = etree.SubElement(parents[0], "list4", id=generate_id("list4"), listType="structured")
            item = etree.SubElement(parents[1], "item4", id=generate_id("item4"))
            item.append(p_elem)
            parents[2] = None
        else:
            if parents[2] is None:
                parents[2] = etree.SubElement(parents[0], "listN", id=generate_id("listN"), listType="structured")
            item = etree.SubElement(parents[2], "itemN", id=generate_id("itemN"))
            item.append(p_elem)

    for body in root_input.findall("body"):
        lines = (body.text or '').strip().splitlines()
        parents = [list3, None, None]
        for line in lines:
            match = re.match(r"(\d+(?:\.\d+)*)(.*?)\s+([ivx\d]+)$", line.strip())
            if match:
                number, title, page = match.groups()
                level = len(number.split('.'))
                insert_item(level, number, title, page, parents)

    # Back Matter
    for back in root_input.findall("back"):
        lines = (back.text or '').strip().splitlines()
        for line in lines:
            parts = line.strip().rsplit(" ", 1)
            if len(parts) == 2:
                title, page = parts
                item2 = etree.SubElement(front_list2, "item2", id=generate_id("item2"))
                p_elem = etree.SubElement(item2, "p")
                xg1 = etree.SubElement(p_elem, "xrefGrp")
                etree.SubElement(xg1, "xref", ref=f"auto-back-{title.lower().replace(' ', '-')}"
                                  ).text = f"<i>{title}</i>"
                xg2 = etree.SubElement(p_elem, "xrefGrp")
                pn = etree.SubElement(xg2, "pageNum", pageId=page)
                etree.SubElement(pn, "xref", ref=f"auto-back-milestone-{page}").text = page

    return etree.tostring(textMatter, encoding='unicode', pretty_print=True)

# GUI
selected_file = ""

def browse_file():
    global selected_file
    selected_file = filedialog.askopenfilename(filetypes=[("XML Files", "*.xml")])
    file_label.config(text=os.path.basename(selected_file))

def convert_file():
    if not selected_file:
        messagebox.showerror("Error", "Please select an XML file first.")
        return
    try:
        output = process_xml(selected_file)
        output_path = selected_file.replace(".xml", "_generated_toc.xml")
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(output)
        messagebox.showinfo("Success", f"TOC XML saved to:\n{output_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to process: {e}")

# Tkinter Setup
root = tk.Tk()
root.title("TOC Generator - Full Depth")
root.geometry("450x250")
tk.Label(root, text="TOC XML Generator", font=("Helvetica", 16)).pack(pady=10)
tk.Button(root, text="Select XML File", command=browse_file).pack(pady=5)
file_label = tk.Label(root, text="No file selected", fg="blue")
file_label.pack(pady=5)
tk.Button(root, text="Submit & Generate TOC", command=convert_file, bg="green", fg="white").pack(pady=20)
root.mainloop()
