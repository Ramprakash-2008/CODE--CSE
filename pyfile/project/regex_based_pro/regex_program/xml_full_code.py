import re

# Step 1: Read the original XML
with open("read.xml", "r", encoding="utf-8") as file:
    xml_contents = file.read()

# Containers for outputs
numbers_only = []       # List of "(number)"
id_number_dict = {}     # {table_id: "(number)"}
xrefs = []              # List of '<x ref="table_id">(number)</x>'

def process_tablegroup(match):
    group = match.group(0)

    # Extract tableGroup ID
    id_match = re.search(r'<tableGroup\b[^>]*\bid="([^"]+)"', group)
    table_id = id_match.group(1) if id_match else None
    if not table_id:
        return group

    # Match first "(number)" without a space
    content_match = re.search(
        r'(<tbody>.*?<row>.*?<entry[^>]*>\s*<p>)(\(\d+\))(\s*</p>)',
        group,
        re.DOTALL
    )

    if content_match:
        before, number, after = content_match.groups()

        # Save outputs
        numbers_only.append(number)
        id_number_dict[table_id] = number
        xref = f'<x ref="{table_id}">{number}</x>'
        xrefs.append(xref)

        # Replace in XML
        group = group[:content_match.start()] + f'{before}{xref}{after}' + group[content_match.end():]

    return group

# Step 2: Perform replacements across all <tableGroup> blocks
modified_xml = re.sub(
    r'<tableGroup\b[^>]*>.*?</tableGroup>',
    process_tablegroup,
    xml_contents,
    flags=re.DOTALL
)

# Step 3: Write modified XML to file
with open("read_modified.xml", "w", encoding="utf-8") as file:
    file.write(modified_xml)

# Step 4: Display the outputs
print("✅ List of (number) values:")
print(numbers_only)

print("\n✅ Dictionary of table_id → (number):")
print(id_number_dict)

print("\n✅ <x ref> tags:")
for tag in xrefs:
    print(tag)

print("\n✅ Modified XML saved to 'read_modified.xml'")
