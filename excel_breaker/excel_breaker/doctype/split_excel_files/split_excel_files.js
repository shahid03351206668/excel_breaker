// Copyright (c) 2024, Codes Soft and contributors
// For license information, please see license.txt

frappe.ui.form.on( 'Split Excel Files', {
	generate_files ( frm ) {
		if ( frm.doc.attach_file && !frm.doc.files_generated ) {
			if ( frm.doc.no_of_rows && frm.doc.no_of_rows != 0 ) {
				frappe.call( {
					method: 'excel_breaker.excel_breaker.doctype.split_excel_files.split_excel_files.split_file',
					freeze: true,
					args: {
						doc_name: frm.doc.name,
						file_path: frm.doc.attach_file,
						chunk_size: frm.doc.no_of_rows
					},
					callback: function ( response ) {
						if ( response ) {
							if ( response.message ) {
								frm.set_value( "files_generated", 1 )
								frm.save_or_update()
								frm.reload_doc()
							}
						}
					}
				} )
			} else {
				frappe.throw( "Please Enter No of rows you want the file break onto." );
			}
		} else {
			frappe.throw( "File Link Not Found" );
		}
	}
} );
