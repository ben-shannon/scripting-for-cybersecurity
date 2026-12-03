students = {
    frozenset({"John", "C00012322"}): (84, 45),
    frozenset({"Aoife", "C00034567"}): (72, 90),
    frozenset({"Liam", "C00045678"}): (65, 58),
}
print(students)

# looking one up
print(students[frozenset({"John", "C00012322"})])