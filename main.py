from pyscript import display, document

# Class definition
class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"Hello, I am {self.name} from section {self.section}. My favorite subject is {self.favorite_subject}."

# ✅ Allowed subjects only
allowed_subjects = [
    "PE", "TLE", "Math", "English", "Science",
    "ICT", "VE", "Music", "Filipino", "CAT", "Social Studies"
]

# ✅ Classmates list (Emerald section)
classmates = [
    Classmate("Margaux J. Alotaya", "Emerald", "Math"),
    Classmate("David Andrew K. Alwit", "Emerald", "Science"),
    Classmate("Shean Terrenze O. Aquino", "Emerald", "English"),
    Classmate("Opdesh S. Brar", "Emerald", "Social Studies"),
    Classmate("Cen Mar Gabriel D. Chavez", "Emerald", "ICT"),
    Classmate("Reese Blesilda W. Chua", "Emerald", "Science"),
    Classmate("Samuel Joshua De Los Santos", "Emerald", "PE"),  # will still show
    Classmate("Carl Jaden M. Estabillo", "Emerald", "Math"),
    Classmate("Janinna Arelie F. Faner", "Emerald", "Music"),
    Classmate("Lesvie Mae A. Fernandez", "Emerald", "Music"),
    Classmate("Benjamin Miguel B. Gale", "Emerald", "PE"),
    Classmate("Joshua Melroy Garcia", "Emerald", "Science"),
    Classmate("Ekamnoor K. Gill", "Emerald", "Math"),
    Classmate("Simrat Kaur", "Emerald", "English"),
    Classmate("Lewis Ezekiel B. Laeda", "Emerald", "Social Studies"),
    Classmate("Alyza Kate O. Lusica", "Emerald", "ICT"),
    Classmate("Sophia Issabel C. Macala", "Emerald", "Science"),
    Classmate("Zaia Chryzelle D. Macas", "Emerald", "Music"),
    Classmate("Kaitlin Pia G. Maranan", "Emerald", "Music"),
    Classmate("Padme Havilah A. Montemayor", "Emerald", "Science"),
    Classmate("Hanna Yasmin M. Musor", "Emerald", "English"),
    Classmate("Wilwen Benedict P. Omnes", "Emerald", "Math"),
    Classmate("Rochel M. Oreiro", "Emerald", "Social Studies"),
    Classmate("Travis Reiley Platon", "Emerald", "ICT"),
    Classmate("Aion P. Ramirez", "Emerald", "Science"),
    Classmate("Matt Sky L. Razonable", "Emerald", "PE"),
    Classmate("Eris Russell I. Salvador", "Emerald", "Science"),
    Classmate("Toni Rianne M. Salvador", "Emerald", "Music"),
    Classmate("Lucilind A. Silleza", "Emerald", "Music"),
    Classmate("Kushdeep S. Tiwari", "Emerald", "Math"),
    Classmate("Sofia Leona S. Villanueva", "Emerald", "Science")
]

# Add classmate
def add_classmate(e):
    name = document.getElementById("classmate1").value.strip()
    section = document.getElementById("section").value.strip()
    subject = document.getElementById("subject").value.strip().title()

    if name == "" or section == "" or subject == "":
        display("⚠️ Please fill out all fields.\n", append=True, target="output")
        return

    # ✅ Check allowed subjects
    if subject not in allowed_subjects:
        display("❌ Invalid subject! Choose from: " + ", ".join(allowed_subjects) + "\n",
                append=True, target="output")
        return

    new_student = Classmate(name, section, subject)
    classmates.append(new_student)

    display(f"✅ {name} added successfully!\n", append=True, target="output")

    # Clear inputs
    document.getElementById("classmate1").value = ""
    document.getElementById("section").value = ""
    document.getElementById("subject").value = ""

# Show classmates
def show_classmates(e):
    document.getElementById('output').innerHTML = ""

    display("📋 Classmate Introductions:\n\n", target="output")

    for student in classmates:
        display("• " + student.introduce() + "\n", append=True, target="output")
