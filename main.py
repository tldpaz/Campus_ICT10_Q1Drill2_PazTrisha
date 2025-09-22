from pyscript import document

def clear_output():
    output = document.getElementById("output")
    output.innerHTML = ""

def generate_message(event=None):
    clear_output()
    name = document.getElementById("name").value
    age = document.getElementById("age").value
    school = document.getElementById("school").value

    # Multiline string with escape characters
    profile = f"""
    <span class="profile-title"><i class="fa-solid fa-user icon"></i>Student Profile</span><br>
    Name\t: {name}<br>
    Age\t: {age}<br>
    School\t: {school}<br>
    <div class="notes">
        <span class="note-icon"><i class="fa-solid fa-pen-to-square"></i></span>
        <b>Notes:</b><br>
        <pre>
{name} is currently {age} years old and studies at {school}.
This information was gathered through input fields and displayed using
a multiline string in Python via PyScript.
        </pre>
    </div>
    """

    document.getElementById("output").innerHTML = profile

# Attach event listener to button
document.getElementById("generate-btn").addEventListener("click", generate_message)