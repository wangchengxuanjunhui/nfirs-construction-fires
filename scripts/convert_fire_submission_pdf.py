# -*- coding: utf-8 -*-
import os
import win32com.client as win32

BASE = r"C:\Users\ThinkBook\Desktop\Fire Safety Journal-施工期火灾大修"
SRC = os.path.join(BASE, "Manuscript_fire_v2_Fire_submission.docx")
DST = os.path.join(BASE, "Manuscript_fire_v2_Fire_submission.pdf")

word = win32.DispatchEx("Word.Application")
word.Visible = False
word.DisplayAlerts = 0
try:
    doc = word.Documents.Open(SRC, ReadOnly=True)
    try:
        doc.Fields.Update()
    except Exception as e:
        print("fields update warn:", e)
    doc.ExportAsFixedFormat(DST, 17)
    print("pdf:", DST)
    print("word pages:", doc.ComputeStatistics(2))
    print("word words:", doc.ComputeStatistics(0))
    doc.Close(False)
finally:
    word.Quit()
