import pypandoc

input_file = "Banking_Management_System_Report.md"
output_file = "Banking_Management_System_Report.pdf"

pypandoc.convert_text(
    open(input_file, "r").read(),
    to="pdf",
    format="md",
    outputfile=output_file,
    extra_args=["--standalone"]
)

print("PDF generated:", output_file)
