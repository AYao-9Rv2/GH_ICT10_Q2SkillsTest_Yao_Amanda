# working with dictionaries
from pyscript import display

def club(e):
    art_club = {
    'cname':'art club',
    'desc':'a club for creative minds',
    'mtime':'every tuesdays and thurdays',
    'loc':'art room',
    'mod':'maam suarez',
    'cat':'non-academic',
    'mem':'30+'
} 

    display(f"𐙚 club name: {art_club['cname']}", target='output')
    display(f"𐙚 description: {art_club['desc']}", target='output')
    display(f"𐙚 meeting time: {art_club['mtime']}", target='output')
    display(f"𐙚 location: {art_club['loc']}", target='output')
    display(f"𐙚 moderator: {art_club['mod']}", target='output')
    display(f"𐙚 category: {art_club['cat']}", target='output')
    display(f"𐙚 members: {art_club['mem']}", target='output')
