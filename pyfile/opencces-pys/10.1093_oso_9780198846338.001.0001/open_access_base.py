import os
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime
import re

def process_zip(zip_filename):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    log_file = os.path.join(base_dir, 'log_error.txt')
    zip_path = os.path.join(base_dir, zip_filename)

    found_creativecommons = False
    found_titleverso = False
    pdf_filename = "UNKNOWN"
    parse_error = False

    if not os.path.isfile(zip_path):
        print(f"❌ ZIP not found: {zip_path}")
        return

    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            xml_files = [f for f in zip_ref.namelist() if f.endswith('.xml')]
            print(f"📦 ZIP contains XML files: {xml_files}")

            if not xml_files:
                print("❌ No XML files found in ZIP.")
                return

            for xml_file in xml_files:
                with zip_ref.open(xml_file) as f:
                    try:
                        xml_content = f.read().decode('utf-8')
                        root = ET.fromstring(xml_content)
                    except ET.ParseError as e:
                        print(f"❌ XML Parse Error: {e}")
                        parse_error = True
                        continue

                    # 1. Extract PDF filename from webPDF tag
                    for item in root.findall(".//metaDescribes[@predicate='webPDF']"):
                        if item.text:
                            pdf_filename = item.text.strip()
                            print(f"📄 Extracted PDF filename: {pdf_filename}")
                            break

                    # 2. Search <miscMatter class="titleverso"> for 'creativecommons'
                    for misc in root.findall(".//miscMatter[@class='titleverso']"):
                        found_titleverso = True
                        content = ET.tostring(misc, encoding='unicode')
                        if re.search(r"creativecommons", content, re.IGNORECASE):
                            found_creativecommons = True
                            print("🎯 Found 'creativecommons' in titleverso")
                        else:
                            print("❌ 'creativecommons' NOT found in titleverso")
                        break

                    break  # Only process first valid XML

        # 3. Check if PDF exists
        pdf_path = os.path.join(base_dir, pdf_filename)
        pdf_status = "Found" if os.path.isfile(pdf_path) else "Not Found"
        print(f"📁 PDF Status: {pdf_status} → {pdf_path}")

        # 4. Log result
        log_line = (
            f"[{datetime.now()}] ZIP: {zip_filename}, "
            f"XML: {xml_file}, PDF: {pdf_filename}, PDF Status: {pdf_status}, "
            f"CreativeCommons: {'Found' if found_creativecommons else 'Not Found'}, "
            f"XML Parse: {'Failed' if parse_error else 'Success'}"
        )
        with open(log_file, 'a', encoding='utf-8') as lf:
            lf.write(log_line + '\n')

        print(f"📝 Logged to: {log_file}")

    except zipfile.BadZipFile:
        print("❌ Invalid ZIP file.")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

# ✅ Example usage
if __name__ == "__main__":
    process_zip("10.1093_oso_9780198846338.001.0001.zip")  # <- name of your zip
