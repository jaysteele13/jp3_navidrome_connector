# Purpose of this file is to move the song into Navidrome PATH 
# This will be kept in the constants path!

# In here we will establish the format of the files in Navidrome

# The format is actually irrelevant here. For now we could just move in the file.

# Navidrome only reads the id3 data. For now just move song (once populated with id3 or other relevant agging data) Move the song into the path!

# Should this be a class?

# Must maintain consistent aming convention accross all of the file names.

# Song Name - Artist Name
# For handyness we may be able to tag an song with image metadata. We could either do this or we could do Folders like:
# Artist/Album

# So an olivia rodrigo song in SOUR like good 4 u would be saved like Olivia Rodrigo/SOUR/good 4 u.mp3
#. Maybe this would be better long term to delete songs off of navidrome
# Though I am unsure how navidrome handle this and how I will manage this. I should just migrate a song for now and
# Experiment

from utils.constants import NAVIDROME_PATH
from utils.util import get_filename_extension

# Library to move files in Python
import shutil
from pathlib import Path

def _format_song_file_name(song):
	# Will want each track to be Artist Title / or do we want folders? Either way it must be something
	# Song is of type: Song which has: title, artist, album, year, genre (year and genre are optional)
	return f"{song.artist} - {song.title}"


# This function will take the db session (dk if I need it here? and for now just the upload file)
def add_song_to_server(song, upload_file):
	print(f"Migrating File to DB path: {NAVIDROME_PATH}")
	# Must ensure the file name is matched up to the metadata in the song.
	# For now we will not do this to see how Navidrome reads the song
	song_file_name = (_format_song_file_name(song)) + "." + (get_filename_extension(upload_file.filename, literal=True))
	print(f"Here is the proposed song file name: {song_file_name}")

	upload_dir = Path(NAVIDROME_PATH)
	dest = upload_dir / Path(song_file_name).name
	# Write this song to file
	with dest.open("wb") as file_buffer:
		shutil.copyfileobj(upload_file.file, file_buffer)
		
	print(f"Saved to: {str(dest)}")
	
	# Should return the error response
	
