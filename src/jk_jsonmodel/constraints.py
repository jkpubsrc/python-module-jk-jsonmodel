

__all__ = (
	"minValue", "maxValue", "valueIn", "minLength", "maxLength",
	"minSize", "maxSize",
	"matchRegEx", "tcpPort", "absPOSIXPath", "absWindowsPath",
	"ipAddress", "ip4Address", "ip6Address", "hostNameOrIP4Address", "hostNameOrIP6Address", "hostNameOrIPAddress", "hostName",
)


import os
import typing
import re
import ipaddress
import collections.abc

from .AbstractConstraint import AbstractConstraint
from .jclasses import JMDict, JMList





################################################################################################################################

#
# apply to: int, float
#
class _MinValue(AbstractConstraint):

	def __init__(self, value:int|float) -> None:
		self.__value = value
	#

	def __call__(self, value:int|float) -> str|None:
		assert isinstance(value, (int,float)) and not isinstance(value, bool)
		if value >= self.__value:
			return None
		return ">= {}".format(repr(self.__value))
	#

#

# --------------------------------------------------------------------------------------------------------------------------------

#
# apply to: int, float
#
class _MaxValue(AbstractConstraint):

	def __init__(self, value:int|float) -> None:
		self.__value = value
	#

	def __call__(self, value:int|float) -> str|None:
		assert isinstance(value, (int,float)) and not isinstance(value, bool)
		if value <= self.__value:
			return None
		return "<= {}".format(repr(self.__value))
	#

#

################################################################################################################################

#
# apply to: str, int, float, bool
#
class _ValueIn(AbstractConstraint):

	def __init__(self, values) -> None:
		self.__values = values
	#

	def __call__(self, value) -> str|None:
		if value in self.__values:
			return None
		return "in {}".format(repr(self.__values))
	#

#

################################################################################################################################

#
# apply to: str
#
class _MinLength(AbstractConstraint):

	def __init__(self, value:int) -> None:
		self.__value = value
	#

	def __call__(self, value:str) -> str|None:
		assert isinstance(value, str)
		if len(value) >= self.__value:
			return None
		return "length >= {}".format(repr(self.__value))
	#

#

# --------------------------------------------------------------------------------------------------------------------------------

#
# apply to: str
#
class _MaxLength(AbstractConstraint):

	def __init__(self, value:int) -> None:
		self.__value = value
	#

	def __call__(self, value:str) -> str|None:
		assert isinstance(value, str)
		if len(value) <= self.__value:
			return None
		return "length <= {}".format(repr(self.__value))
	#

#

# --------------------------------------------------------------------------------------------------------------------------------

#
# apply to: str
#
class _MatchesRegEx(AbstractConstraint):

	def __init__(self, regExPatternStr:str) -> None:
		self.__regExPatternStr = regExPatternStr
		self.__regExPattern = re.compile(regExPatternStr)
	#

	def __call__(self, value) -> str|None:
		assert isinstance(value, str)
		m = self.__regExPattern.fullmatch(value)
		if m:
			return None
		return "/{}/".format(repr(self.__regExPatternStr)[1:-1])
	#

#

################################################################################################################################

#
# apply to: JMDict, JMList
#
class _MinSize(AbstractConstraint):

	def __init__(self, value) -> None:
		self.__value = value
	#

	def __call__(self, value:JMDict|JMList) -> str|None:
		assert isinstance(value, (JMDict, JMList))
		if len(value) >= self.__value:
			return None
		return "size >= {}".format(repr(self.__value))
	#

#

# --------------------------------------------------------------------------------------------------------------------------------

#
# apply to: JMDict, JMList
#
class _MaxSize(AbstractConstraint):

	def __init__(self, value) -> None:
		self.__value = value
	#

	def __call__(self, value:JMDict|JMList) -> str|None:
		assert isinstance(value, (JMDict, JMList))
		if len(value) <= self.__value:
			return None
		return "size <= {}".format(repr(self.__value))
	#

#

################################################################################################################################

class _ValidTCPPort(AbstractConstraint):

	def __call__(self, value) -> str|None:
		assert isinstance(value, int)
		assert not isinstance(value, bool)
		if 0 < value <= 65535:
			return None
		return "TCP port"
	#

#

################################################################################################################################

class _AbsolutePOSIXPath(AbstractConstraint):

	def __call__(self, value) -> str|None:
		assert isinstance(value, str)
		if not value.startswith("/"):
			return "absolute POSIX path"

		if "//" in value:
			return "absolute POSIX path"
		#value = value.replace("\\\\", "x")
		for c in value:
			if c in "|\0*?\\<>:":
				return "absolute POSIX path"
		return None
	#

#

# --------------------------------------------------------------------------------------------------------------------------------

class _AbsoluteWindowsPath(AbstractConstraint):

	def __call__(self, value:str) -> str|None:
		assert isinstance(value, str)

		if re.fullmatch(r"[a-zA-Z]:\\.+", value) is None:
			return "absolute Windows path"

		path = value[3:]

		if path.endswith("\\") and path != "":
			return "absolute Windows path"

		if "\\\\" in path:
			return "absolute Windows path"

		for c in path:
			if c in "|\0*?/<>:":
				return "absolute Windows path"

		return None
	#
#

class _AbsoluteWindowsPathOrUNC(AbstractConstraint):

	def __call__(self, value:str) -> str|None:
		assert isinstance(value, str)

		# Drive-qualified absolute Windows path.
		if re.fullmatch(r"[a-zA-Z]:\\.*", value):
			path = value[3:]

			if path.endswith("\\") and path != "":
				return "absolute Windows path or UNC path"

			if "\\\\" in path:
				return "absolute Windows path or UNC path"

			for c in path:
				if c in "|\0*?/<>:":
					return "absolute Windows path or UNC path"

			return None

		# UNC path: \\server\share[\...]
		if re.fullmatch(r"\\\\[^\\]+\\[^\\]+(?:\\.*)?", value):
			path = value[2:]

			if path.endswith("\\"):
				return "absolute Windows path or UNC path"

			if "\\\\" in path:
				return "absolute Windows path or UNC path"

			for c in path:
				if c in "|\0*?/<>:":
					return "absolute Windows path or UNC path"

			return None

		return "absolute Windows path or UNC path"
	#

#

################################################################################################################################

class _ValidIP4Address(AbstractConstraint):

	def __call__(self, value) -> str|None:
		assert isinstance(value, str)
		# https://stackoverflow.com/questions/106179/regular-expression-to-match-dns-hostname-or-ip-address
		m = re.fullmatch(r"(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])", value)
		if m:
			return None
		return "IPv4 address"
	#

#

# --------------------------------------------------------------------------------------------------------------------------------

class _ValidIP6Address(AbstractConstraint):

	def __call__(self, value) -> str|None:
		assert isinstance(value, str)
		try:
			ipaddress.IPv6Address(value)
			return None
		except ValueError:
			return "IPv6 address"
	#

#

################################################################################################################################

class _ValidHostName(AbstractConstraint):

	def __call__(self, value) -> str|None:
		assert isinstance(value, str)
		# https://stackoverflow.com/questions/106179/regular-expression-to-match-dns-hostname-or-ip-address
		if len(value) > 253:
			return "hostname"
		for label in value.split("."):
			if len(label) > 63:
				return "hostname"
		#m = re.fullmatch(r"(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0-9\-]*[A-Za-z0-9])", value)
		m = re.fullmatch(
			r"[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?)*",
			value
		)
		if m:
			return None
		return "hostname"
	#

#

################################################################################################################################

class _FileMustExist(AbstractConstraint):

	def __call__(self, value) -> str|None:
		assert isinstance(value, str)
		if os.path.isfile(value):
			return None
		return "file does not exist: " + value
	#

#

class _DirMustExist(AbstractConstraint):

	def __call__(self, value) -> str|None:
		assert isinstance(value, str)
		if os.path.isdir(value):
			return None
		return "directory does not exist: " + value
	#

#

class _BaseDirMustExist(AbstractConstraint):

	def __call__(self, value) -> str|None:
		assert isinstance(value, str)

		path = os.path.abspath(value)
		path = os.path.normpath(path)

		baseDirPath = os.path.dirname(value)
		if baseDirPath == value:
			# this is the root directory.
			# base directories of the root directory always exist.
			return None

		if os.path.isdir(baseDirPath):
			return None

		return "base directory does not exist: " + baseDirPath
	#

#

################################################################################################################################

class _Or(AbstractConstraint):

	def __init__(self, errMsg:str, *constraints:AbstractConstraint) -> None:
		assert isinstance(errMsg, str)
		assert len(constraints) > 0
		self.__errMsg = errMsg
		self.__constraints = constraints
	#

	def __call__(self, value) -> str|None:
		for c in self.__constraints:
			errMsg = c(value)
			if errMsg is None:
				return None
		return self.__errMsg
	#

#

################################################################################################################################







def minSize(value:int) -> AbstractConstraint:
	assert isinstance(value, int)
	assert value >= 0
	return _MinSize(value)
#

def maxSize(value:int) -> AbstractConstraint:
	assert isinstance(value, int)
	assert value >= 0
	return _MaxSize(value)
#

def minValue(value:int|float) -> AbstractConstraint:
	assert isinstance(value, (int,float))
	assert not isinstance(value, bool)
	return _MinValue(value)
#

def maxValue(value:int|float) -> AbstractConstraint:
	assert isinstance(value, (int,float))
	assert not isinstance(value, bool)
	return _MaxValue(value)
#

def valueIn(value:set|list|tuple|typing.Any, *args) -> AbstractConstraint:
	if len(args) == 0:
		if isinstance(value, str):
			return _ValueIn([value])
		if isinstance(value, collections.abc.Mapping):
			return _ValueIn([value])
		if isinstance(value, collections.abc.Collection):
			return _ValueIn(value)
		return _ValueIn([value])
	else:
		return _ValueIn([value, *args])
#

def minLength(value:int) -> AbstractConstraint:
	assert isinstance(value, int)
	assert value >= 0
	return _MinLength(value)
#

def maxLength(value:int) -> AbstractConstraint:
	assert isinstance(value, int)
	assert value >= 0
	return _MaxLength(value)
#

def matchRegEx(regExPattern:str) -> AbstractConstraint:
	assert isinstance(regExPattern, str)
	return _MatchesRegEx(regExPattern)
#

def tcpPort() -> AbstractConstraint:
	return _ValidTCPPort()
#

def absPOSIXPath() -> AbstractConstraint:
	return _AbsolutePOSIXPath()
#

def absWindowsPath(*, bAllowUNC:bool = False) -> AbstractConstraint:
	assert isinstance(bAllowUNC, bool)
	if bAllowUNC:
		return _AbsoluteWindowsPathOrUNC()
	else:
		return _AbsoluteWindowsPath()
#

def ipAddress() -> AbstractConstraint:
	return _Or("IP address", _ValidIP4Address(), _ValidIP6Address())
#

def ip4Address() -> AbstractConstraint:
	return _ValidIP4Address()
#

def ip6Address() -> AbstractConstraint:
	return _ValidIP6Address()
#

def hostNameOrIP4Address() -> AbstractConstraint:
	return _Or("hostname or IPv4 address", _ValidIP4Address(), _ValidHostName())
#

def hostNameOrIP6Address() -> AbstractConstraint:
	return _Or("hostname or IPv6 address", _ValidIP6Address(), _ValidHostName())
#

def hostNameOrIPAddress() -> AbstractConstraint:
	return _Or("hostname or IP address", _ValidIP4Address(), _ValidIP6Address(), _ValidHostName())
#

def hostName() -> AbstractConstraint:
	return _ValidHostName()
#

# --------------------------------------------------------------------------------------------------------------------------------

def fileMustExist() -> AbstractConstraint:
	return _FileMustExist()
#

def dirMustExist() -> AbstractConstraint:
	return _DirMustExist()
#

def baseDirMustExist() -> AbstractConstraint:
	return _BaseDirMustExist()
#



