import os
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime
import re

def open_access(zip_file, pdf_folder, log_file='logs/pdf_check_log.txt'):
    # 1. Validate zip file
    if not os.path.isfile(zip_file):
        print(f"❌ Error: ZIP file not found → {zip_file}")
        return

    # 2. Auto-create log folder
    log_dir = os.path.dirname(log_file)
    if log_dir and not os.path.exists(log_dir):
        os.makedirs(log_dir, exist_ok=True)
        print(f"📂 Log folder created: {log_dir}")

    # 3. Construct expected PDF name from ZIP filename
    base_name = os.path.splitext(os.path.basename(zip_file))[0]
    expected_pdf_path = os.path.join(pdf_folder, base_name + ".pdf")
    
    log_entries = []
    found_open_access_title = False
    found_creativecommons = False

    try:
        with zipfile.ZipFile(zip_file, 'r') as zip_ref:
            xml_files = [f for f in zip_ref.namelist() if f.endswith('.xml')]
            print(f"🔍 XML files in ZIP: {xml_files}")

            for xml_file in xml_files:
                print(f"📄 Checking: {xml_file}")
                with zip_ref.open(xml_file) as f:
                    xml_content = f.read().decode('utf-8')

                    try:
                        root = ET.fromstring(xml_content)

                        for misc_matter in root.findall(".//miscMatter"):
                            cls = misc_matter.attrib.get('class', '').strip().lower()
                            if cls == 'titleverso':
                                found_open_access_title = True
                                full_xml = ET.tostring(misc_matter, encoding='unicode')
                                print(f"\n✅ <miscMatter class='titleverso'> content:\n{full_xml}\n")

                                # Search for "creativecommons" in full XML block
                                matches = re.findall(r"creativecommons", full_xml, re.IGNORECASE)
                                if matches:
                                    print("🎯 Found word(s):", matches)
                                    found_creativecommons = True
                                else:
                                    print("❌ Word 'creativecommons' not found inside the tag.")
                                break

                        if found_open_access_title:
                            break

                    except ET.ParseError as e:
                        print(f"❌ Error parsing XML in {xml_file}: {e}")
        
        # 4. Check for PDF
        if os.path.isfile(expected_pdf_path):
            pdf_status = "PDF Found"
        else:
            pdf_status = "PDF Not Found"
        print(f"\n📄 Expected PDF Path: {expected_pdf_path}")
        print(f"🧾 PDF Status: {pdf_status}")

        # 5. Log everything
        log_line = f"[{datetime.now()}] ZIP: {base_name}, PDF: {base_name}.pdf, PDF Status: {pdf_status}, CreativeCommons: {'Found' if found_creativecommons else 'Not Found'}"
        log_entries.append(log_line)

        with open(log_file, 'a', encoding='utf-8') as log_f:
            for entry in log_entries:
                log_f.write(entry + '\n')
        print(f"📝 Log written to: {os.path.abspath(log_file)}")

    except zipfile.BadZipFile:
        print("❌ Not a valid ZIP file.")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

# Example usage
zip_path = r"C:\Users\ADMIN\Documents\pyfile\opencces-pys\10.1093_oso_9780198846338.001.0001\10.1093_oso_9780198846338.001.0001.zip"
pdf_folder = r"C:\Users\ADMIN\Documents\pyfile\opencces-pys\10.1093_oso_9780198846338.001.0001\print pdf"
log_file = r"C:\Users\ADMIN\Documents\pyfile\opencces-pys\10.1093_oso_9780198846338.001.0001\log_file\log_error.txt"
open_access(zip_path, pdf_folder, log_file)
