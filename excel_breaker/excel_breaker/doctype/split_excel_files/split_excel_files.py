# Copyright (c) 2024, Codes Soft and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import get_site_base_path, cint, cstr
from frappe.utils.file_manager import save_url
import pandas as pd
import os
import shutil


class SplitExcelFiles(Document):
    pass


def move_file(filename, site):
    try:
        shutil.move(
            f"/home/frappe/frappe-bench/sites/{filename}",
            f"/home/frappe/frappe-bench/sites/{site}/public/files/{filename}",
        )
    except Exception as e:
        error_message = frappe.get_traceback() + "File Path Error \n" + cstr(e)
        frappe.log_error(error_message, "File Path Error")


@frappe.whitelist()
def split_file(doc_name, file_path, chunk_size=1000):
    if file_path:
        chunk_size = cint(chunk_size)
        site = get_site_base_path()[2:]
        file_link = file_path.split("/")[-1]
        filename, file_type = file_link.split(".")
        file_type = cstr(file_type).lower()
        df = pd.DataFrame()
        if file_type == "csv":
            df = pd.read_csv(site + file_path)
        elif file_type in ["xls", "xlsx"]:
            df = pd.read_excel(site + file_path)
        num_chunks = len(df) // chunk_size + (1 if len(df) % chunk_size != 0 else 0)

        for i in range(num_chunks):
            start_index = i * chunk_size
            end_index = min((i + 1) * chunk_size, len(df))
            chunk = df.iloc[start_index:end_index]
            file_name = f"{filename} {i+1}.{file_type}"
            if file_type == "csv":
                chunk.to_csv(file_name, index=False)
            elif file_type in ["xls", "xlsx"]:
                chunk.to_excel(file_name, index=False)
            move_file(file_name, site)
            save_url(
                f"/files/{file_name}",
                file_name,
                "Split Excel Files",
                doc_name,
                "Home/Attachments",
                1,
            )
            os.remove(f"./{site}/public/files/{file_name}")
        return True
    return False
