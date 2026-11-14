from pydantic import BaseModel, ConfigDict
from sqlmodel import SQLModel, Field 
from sqlalchemy import UniqueConstraint, String
from uuid import uuid4, UUID

class Song_Metadata(SQLModel):
	model_config = ConfigDict(str_strip_whitespace=True, validate_assigment=True)
	
	title: str = Field(sa_type=String(collation="NOCASE"), index=True)
	artist: str = Field(sa_type=String(collation="NOCASE"), index=True)
	album: str = Field(sa_type=String(collation="NOCASE"), index=True)
	year: int | None
	genre: str | None
	
	__table_args__ = (
		UniqueConstraint("title", "artist", "album", name="uq_song_artist_album"),
	)


# Create Song Table # should be Songs delete in SQL and try again  
class Song(Song_Metadata, table=True):
	# Additional; Fields
	id: UUID = Field(default_factory=uuid4, primary_key=True)
	
	file_path: str # required
	album_path: str | None = None # can be optional files so therefore be empty
	artist_path: str | None = None # can be optional files
	

# Error Class
class ErrorResponse(BaseModel):
	reason: str
	status_code: int
	
	







