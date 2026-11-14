from utils.classes import ErrorResponse, Song
from fastapi.responses import JSONResponse
from fastapi import UploadFile
# inherit session to begin to make Database Calls!
from backend.db.db import SessionDep
from sqlalchemy import select

# for file extension
import re

from utils.constants import INVALID_VALUES_RESP, DUPLICATE_ENTRY_RESP, ALLOWED_FILE_TYPES


def _duplicate_song(song: Song, session: SessionDep):
	# Query to see if these match something in the db
	query = (
		select(Song.id)
		.where(
			Song.title == song.title,
			Song.album == song.album,
			Song.artist == song.artist,
			).limit(1)
		)
	return session.exec(query).first() is not None
			
	# query to find song in DB
	
	

def error_response(error: ErrorResponse) -> JSONResponse:
	return JSONResponse(status_code=error.status_code, content=error.model_dump())
	
	
	
def validate_song(song: Song, session: SessionDep) -> ErrorResponse:
	# Should return something like  class
	
	print("Validate Song (Blank for Now) Check in Read and ensure this song does not alreayd exist")
	
	# Strip title, artist amd album and ensure SPACe was not entered
	# We should then validate aginst the DB as the most likely fialed issue will be index error (already exists)
	# GET call to db to ensure one does not already match. Add song will validate against potential other database issues
	# strip the required fields for song here
	
	# If value is Space
	if not song.title or not song.artist or not song.album:
		return INVALID_VALUES_RESP
	elif _duplicate_song(song, session):
	# If three values already exist (strip then also)
		return DUPLICATE_ENTRY_RESP
	
	return ErrorResponse(status_code=200, reason="Song Successfully Validated!")

def validate_file(song_file: UploadFile, session: SessionDep) -> ErrorResponse:
	
	match = re.search(r"\.([^./\\]+)$", song_file.filename) # get last bullt point for file extension	filename_ext = re.search(r"\.([^./\\]+)$", song_file.filename) # get last bullt point for file extension
	if match is None:
		return ErrorResponse(reason=f"No file extension was found for file: {song_file.filename}")
	filename_ext = match.group(1)
		
	if filename_ext not in ALLOWED_FILE_TYPES:
		return ErrorResponse(reason=f"Unsupported file type: {filename_ext}", status_code=415)
			
	
	return ErrorResponse(status_code=200, reason="Song File Validated!")
