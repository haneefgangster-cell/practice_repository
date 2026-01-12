f = open("filehandling1.txt", "w")
f.write("This is write mode.\n")
f.write("Old content is overwritten.\n")
f.close()

f = open("filehandling.txt", "a")
f.write("This line is added using append mode.\n")
f.close()


