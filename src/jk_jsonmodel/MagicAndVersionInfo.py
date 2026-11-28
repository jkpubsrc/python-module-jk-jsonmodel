

import typing

# import jk_typing
import jk_prettyprintobj
# import jk_logging

from .JMLocation import JMLocation





class MagicAndVersionInfo(jk_prettyprintobj.DumpMixin):

	################################################################################################################################
	## Constants
	################################################################################################################################

	def __init__(self,
			identifier:str,
			version:int,
			location:JMLocation,
		) -> None:
		assert isinstance(identifier, str)
		assert isinstance(version, int)
		assert isinstance(location, JMLocation)
		self.identifier = identifier
		self.version = version
		self._location = location
	#

	################################################################################################################################
	## Constructor
	################################################################################################################################

	################################################################################################################################
	## Public Properties
	################################################################################################################################

	@property
	def location(self) -> JMLocation:
		return self._location
	#

	################################################################################################################################
	## Helper Methods
	################################################################################################################################

	def _dumpVarNames(self) -> list[str]:
		return [
			"identifier",
			"version",
			"location",
		]
	#

	################################################################################################################################
	## Public Methods
	################################################################################################################################

	#
	# Raise an exception that includes information about this JSON node.
	#
	def fail(self, errMsg:str|None = None):
		if errMsg is None:
			errMsg = "Can't process data"
		raise Exception("{} at {} ({})".format(
			errMsg,
			self._location.jsonPath,
			str(self._location),
		))
	#

	################################################################################################################################
	## Public Static Methods
	################################################################################################################################

#









