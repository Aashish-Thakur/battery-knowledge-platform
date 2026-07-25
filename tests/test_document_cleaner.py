from battery_ai.ingestion.cleaner import DocumentCleaner

cleaner = DocumentCleaner()

print(cleaner._clean_text("     hello    world    "))
print(cleaner._clean_text("hello\n\n\n\n\nworld"))
print(cleaner._clean_text("The     battery     failed."))

print(cleaner._clean_text("      Leading and trailing      "))

print(cleaner._clean_text(""))