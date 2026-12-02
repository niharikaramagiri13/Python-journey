#else if / elif block Tests a new condition if the preceding if condition was false. You can chain multiple of these together.
#example program
temperature = 25
if temperature > 30:
    print("It's hot outside.")
elif temperature >= 20:
    print("The weather is pleasant.")
else:
    print("It's cold outside.")