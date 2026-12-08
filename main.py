
from pyscript import document, display

def candidate_checker(e):
    club_members = ['Godzilla', 'King Ghidorah', 
    'Rodan', 'Mothra', 
    'Mechagodzilla', 'King Kong', 
    'Aaron De Guzman', 'Ms. Adap', 
    'Megatron', 'Optimus Prime', 'Juan Delacruz']
    f_name = document.getElementById('first_name').value
    l_name = document.getElementById('last_name').value
    candidate = f_name + ' ' + l_name
    member_checker = candidate.lower() in club_members
    messages = (
     f'Sorry {candidate}, your name is not on the list.',
     f'Congratulations {candidate}! You are now part of the ICT club.') # 0 and 1, True or False
    document.getElementById('result').innerHTML = messages[member_checker]

def result_checker(e):
    document.getElementById('output').innerHTML = " "
    grade7 = {'Alice Blue', 'Anita Bath', 'Justin Case', 'Istoob Mato'}
    grade8 = {'Row Bin', 'Batt Mann', 'Joe Kerr', 'Paige Turner', 'Pol Pot'}
    grade9 = {'Sheldon Cooper', 'Billy Sparks', 'Tam Nguyen','Rafael Dawinan'}
    grade10 = {'Yotsuba Nakano', 'Miku Nakano', 'Nino Nakano', 'Itsuki Nakano', 'Ichika Nakano',
               'Aaron De Guzman', 'Joaquin Cheng', 'Caleb Ryon', 'Yohan Kim', 'Joshery Pogoy',
               'Luis Solis', 'Pio Serdena', 'Loveiswar Protagonists', 'Nick Austria', 'Jadon Villafuerte'
               'Ethan Castaneda'}
    first_name = document.getElementById('first_name').value
    last_name = document.getElementById('last_name').value
    new_members = first_name + " " + last_name
    new_members_set = {new_members}
    all_members = grade7 | grade8 | grade9 | grade10 | new_members_set
    total_members = len(grade7 | grade8 | grade9 | grade10 | new_members_set)
    members_list = "<br>".join(sorted(all_members))
    document.getElementById('output').innerHTML = f'All members:<br> {members_list}'
    display(f'Total members: {total_members}', target='output')


# Skills test - 2nd Quarter
from pyscript import display, document
non_metals = {
    "H": ["Hydrogen", 1, 1.01],
    "C": ["Carbon", 6, 12.01],
    "N": ["Nitrogen", 7, 14.01],
    "O": ["Oxygen", 8, 16.00],
    "P": ["Phosphorus", 15, 30.97],
    "S": ["Sulfur", 16, 32.06],
    "Se": ["Selenium", 34, 78.97],
}

def element_checker(e):
    document.getElementById('result').innerHTML = " "
    element1 = document.getElementById('element_name').value.strip().title()
# Using .get() - no if statement
    result = non_metals.get(element1, ("Element not found", "-", "-"))
    document.getElementById('result').innerHTML = f"""
    <b>Symbol:</b> {element1}<br>
    <b>Element:</b> {result[0]}<br>
    <b>Atomic Number:</b> {result[1]}<br>
    <b>Atomic Mass:</b> {result[2]}
    """