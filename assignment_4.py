#task 1
'''try:
 sample_file=open("sample.txt",'r')
 reading_file=sample_file.readline()
 reading_line=sample_file.readline()

 print(f"Reading file contents: \n{reading_file}")
 print(reading_line)
 sample_file.close()

except FileNotFoundError:
 print("error:The  file sample.txt was not found")'''

#Task 2
with open("sample.txt", 'w') as sample_file:
    text = input("Enter text to write to the file: ")
    sample_file.write(text + "\n")
print("Data successfully written to sample.txt.")


with open("sample.txt", 'a') as sample_file:
    append_text = input("Enter additional data to append: ")
    sample_file.write(append_text + "\n")
print("Data successfully appended.")


with open("sample.txt", 'r') as sample_file:
    content = sample_file.read()
print("\nFinal content of sample.txt:")
print(content)
