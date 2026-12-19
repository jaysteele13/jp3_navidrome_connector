# General Helper Functions that could be used anywhere:
import re

def get_filename_extension(filename, literal=False):
	# will return extension re object unless literal is true
	FILENAME_REGEX = r"(?<=\.)[a-zA-Z0-9]+$"
	extension = re.search(FILENAME_REGEX, filename)
	
	if literal:
		return extension.group()
	return extension
