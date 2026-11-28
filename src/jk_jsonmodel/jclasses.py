

from __future__ import annotations

import re
import pathlib
import typing

import jk_prettyprintobj



from .JMLocation import JMLocation
from .AbstractConstraint import AbstractConstraint, _packConstraints
from .MagicAndVersionInfo import MagicAndVersionInfo







class AbstractJMElement(jk_prettyprintobj.DumpMixin):

	################################################################################################################################
	## Constructor
	################################################################################################################################

	def __init__(self, location:JMLocation) -> None:
		assert isinstance(location, JMLocation)

		self._location = location
	#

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
		raise NotImplementedError()
	#

	def _buildErrorTypeMismatch(self, typeStr:str) -> Exception:
		assert isinstance(typeStr, str)
		assert typeStr

		if typeStr[0] in "aeiou":
			typeStr = "an " + typeStr
		else:
			typeStr = "a " + typeStr

		return Exception("Expecting value at {} to be {} ({})".format(
			repr(self._location.jsonPath),
			typeStr,
			str(self._location),
		))
	#

	def _buildConstraintViolation(self, constraintText:str) -> Exception:
		assert isinstance(constraintText, str)

		return Exception("Expecting value at {} to match: {} ({})".format(
			repr(self._location.jsonPath),
			constraintText,
			str(self._location),
		))
	#

	def _buildConstraintViolationIndexed(self, i:int, constraintText:str) -> Exception:
		assert isinstance(i, int)
		assert isinstance(constraintText, str)

		return Exception("Expecting value at {}[{}] to match: {} ({})".format(
			repr(self._location.jsonPath),
			i,
			constraintText,
			str(self._location),
		))
	#

	def _buildErrorTypeMismatchIndexed(self, i:int, typeStr:str) -> Exception:
		assert isinstance(i, int)
		assert isinstance(typeStr, str)

		if typeStr[0] in "aeiou":
			typeStr = "an " + typeStr
		else:
			typeStr = "a " + typeStr

		return Exception("Expecting value at {}[{}] to be {} ({})".format(
			repr(self._location.jsonPath),
			i,
			typeStr,
			str(self._location),
		))
	#

	def _buildErrorMissingKey(self, key:str) -> Exception:
		assert isinstance(key, str)

		return Exception("Expecting key {} at {} ({})".format(
			repr(key),
			self._location.jsonPath,
			str(self._location),
		))
	#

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
	## Public Methods
	################################################################################################################################

	def toJSON(self) -> list[int|str|bool|float|None|list|dict]:
		raise NotImplementedError()
	#

	def ensureIsDictE(self) -> JMDict:
		raise NotImplementedError()
	#

	def ensureIsListE(self) -> JMList:
		raise NotImplementedError()
	#

	def ensureIsValueE(self) -> JMValue:
		raise NotImplementedError()
	#

#





class JMValue(AbstractJMElement, jk_prettyprintobj.DumpMixin):

	################################################################################################################################
	## Constructor
	################################################################################################################################

	#
	# Constructor method.
	#
	def __init__(self,
			location:JMLocation,
			data:int|str|bool|float|None = None,
		):
		if data is not None:
			assert isinstance(data, (int, str, bool, float))

		super().__init__(location)

		self._data = data
	#

	################################################################################################################################
	## Public Properties
	################################################################################################################################

	@property
	def data(self) -> int|str|bool|float|None:
		return self._data
	#

	################################################################################################################################
	## Helper Methods
	################################################################################################################################

	def _dumpVarNames(self) -> list[str]:
		return [
			"location",
			"data",
		]
	#

	################################################################################################################################
	## Public Methods
	################################################################################################################################

	def toJSON(self) -> int|str|bool|float|None:
		return self._data
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def __str__(self) -> str:
		s = repr(self._data)
		if s.startswith("'") or s.startswith("\""):
			s = s[1:-1]
		return self.__class__.__name__ + "<(" + s + ")>"
	#

	def __repr__(self) -> str:
		s = repr(self._data)
		if s.startswith("'") or s.startswith("\""):
			s = s[1:-1]
		return self.__class__.__name__ + "<(" + s + ")>"
	#

	# --------------------------------------------------------------------------------------------------------------------------------


	def ensureIsDictE(self):
		raise self._buildErrorTypeMismatch("object")
	#

	def ensureIsListE(self):
		raise self._buildErrorTypeMismatch("list")
	#

	def ensureIsValueE(self) -> JMValue:
		return self
	#

	# def ensureIsValueStrE(self) -> JMValue:
	# 	if not isinstance(self._data, str):
	# 		raise self._buildErrorTypeMismatch("str")
	# 	return self
	# #

	# def ensureIsValueBoolE(self) -> JMValue:
	# 	if not isinstance(self._data, bool):
	# 		raise self._buildErrorTypeMismatch("bool")
	# 	return self
	# #

	# def ensureIsValueIntE(self) -> JMValue:
	# 	if not isinstance(self._data, int):
	# 		raise self._buildErrorTypeMismatch("int")
	# 	return self
	# #

	# def ensureIsValueIntOrFloatE(self) -> JMValue:
	# 	if not isinstance(self._data, (int,float)):
	# 		raise self._buildErrorTypeMismatch("int,float")
	# 	return self
	# #

	# def ensureIsValueFloatE(self) -> JMValue:
	# 	if not isinstance(self._data, float):
	# 		raise self._buildErrorTypeMismatch("float")
	# 	return self
	# #

	# --------------------------------------------------------------------------------------------------------------------------------

	def vIntN(self,
			*constraints:AbstractConstraint,
		) -> int|None:
		if self._data is None:
			return None
		if constraints:
			constraints = _packConstraints(constraints)
		if constraints:
			if isinstance(self._data, int) and not isinstance(self._data, bool):
				errMsg = constraints(self._data)
				if errMsg:
					raise self._buildConstraintViolation(errMsg)
				return self._data
		else:
			if isinstance(self._data, int) and not isinstance(self._data, bool):
				return self._data
		raise self._buildErrorTypeMismatch("integer")
	#

	def vIntE(self,
			*constraints:AbstractConstraint,
		) -> int:
		if self._data is None:
			raise self._buildErrorTypeMismatch("integer")
		if constraints:
			constraints = _packConstraints(constraints)
		if constraints:
			if isinstance(self._data, int) and not isinstance(self._data, bool):
				errMsg = constraints(self._data)
				if errMsg:
					raise self._buildConstraintViolation(errMsg)
				return self._data
		else:
			if isinstance(self._data, int) and not isinstance(self._data, bool):
				return self._data
		raise self._buildErrorTypeMismatch("integer")
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def vFloatN(self,
			*constraints:AbstractConstraint,
		) -> float|None:
		if self._data is None:
			return None
		if constraints:
			constraints = _packConstraints(constraints)
		if constraints:
			if isinstance(self._data, float):
				errMsg = constraints(self._data)
				if errMsg:
					raise self._buildConstraintViolation(errMsg)
				return self._data
		else:
			if isinstance(self._data, float):
				return self._data
		raise self._buildErrorTypeMismatch("float")
	#

	def vFloatE(self,
			*constraints:AbstractConstraint,
		) -> float:
		if self._data is None:
			raise self._buildErrorTypeMismatch("float")
		if constraints:
			constraints = _packConstraints(constraints)
		if constraints:
			if isinstance(self._data, float):
				errMsg = constraints(self._data)
				if errMsg:
					raise self._buildConstraintViolation(errMsg)
				return self._data
		else:
			if isinstance(self._data, float):
				return self._data
		raise self._buildErrorTypeMismatch("float")
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def vNumericN(self,
			*constraints:AbstractConstraint,
		) -> float|int|None:
		if self._data is None:
			return None
		if constraints:
			constraints = _packConstraints(constraints)
		if constraints:
			if isinstance(self._data, (int, float)) and not isinstance(self._data, bool):
				errMsg = constraints(self._data)
				if errMsg:
					raise self._buildConstraintViolation(errMsg)
				return self._data
		else:
			if isinstance(self._data, (int, float)):
				return self._data
		raise self._buildErrorTypeMismatch("numeric")
	#

	def vNumericE(self,
			*constraints:AbstractConstraint,
		) -> float|int:
		if self._data is None:
			raise self._buildErrorTypeMismatch("numeric")
		if constraints:
			constraints = _packConstraints(constraints)
		if constraints:
			if isinstance(self._data, (int, float)) and not isinstance(self._data, bool):
				errMsg = constraints(self._data)
				if errMsg:
					raise self._buildConstraintViolation(errMsg)
				return self._data
		else:
			if isinstance(self._data, (int, float)):
				return self._data
		raise self._buildErrorTypeMismatch("numeric")
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def vBoolN(self) -> bool|None:
		if self._data is None:
			return None
		if isinstance(self._data, bool):
			return self._data
		raise self._buildErrorTypeMismatch("boolean")
	#

	def vBoolE(self) -> bool:
		if self._data is None:
			raise self._buildErrorTypeMismatch("boolean")
		if isinstance(self._data, bool):
			return self._data
		raise self._buildErrorTypeMismatch("boolean")
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def vStrN(self,
			*constraints:AbstractConstraint,
		) -> str|None:
		if self._data is None:
			return None
		if constraints:
			constraints = _packConstraints(constraints)
		if constraints:
			if isinstance(self._data, str):
				errMsg = constraints(self._data)
				if errMsg:
					raise self._buildConstraintViolation(errMsg)
				return self._data
		else:
			if isinstance(self._data, str):
				return self._data
		raise self._buildErrorTypeMismatch("string")
	#

	def vStrE(self,
			*constraints:AbstractConstraint,
		) -> str:
		if self._data is None:
			raise self._buildErrorTypeMismatch("string")
		if constraints:
			constraints = _packConstraints(constraints)
		if constraints:
			if isinstance(self._data, str):
				errMsg = constraints(self._data)
				if errMsg:
					raise self._buildConstraintViolation(errMsg)
				return self._data
		else:
			if isinstance(self._data, str):
				return self._data
		raise self._buildErrorTypeMismatch("string")
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def vPrimitiveN(self,
		) -> str|int|float|bool|None:
		return self._data
	#

	def vPrimitiveE(self,
		) -> str|int|float|bool:
		if self._data is None:
			raise self._buildErrorTypeMismatch("primitive")
		return self._data
	#

#



#
# This class is used internally only.
#
class _JMProperty(AbstractJMElement, jk_prettyprintobj.DumpMixin):

	################################################################################################################################
	## Constructor
	################################################################################################################################

	#
	# Constructor method.
	#
	def __init__(self,
			location:JMLocation,
			key:str,
			value:AbstractJMElement,
		):

		super().__init__(location)
		assert isinstance(key, str)
		assert isinstance(value, AbstractJMElement)

		self._key = key
		self._data = value
	#

	################################################################################################################################
	## Public Properties
	################################################################################################################################

	@property
	def data(self) -> AbstractJMElement:
		return self._data
	#

	@property
	def key(self):
		return self._key
	#

	################################################################################################################################
	## Helper Methods
	################################################################################################################################

	def _dumpVarNames(self) -> list[str]:
		return [
			"location",
			"key",
			"data",
		]
	#

	################################################################################################################################
	## Public Methods
	################################################################################################################################

	def __str__(self):
		return "_JMProperty<( {}={} @ {} )>".format(repr(self._key), repr(self._data), repr(self._location))
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def vDictE(self,
			*constraints:AbstractConstraint,
		) -> JMDict:
		if isinstance(self._data, JMDict):
			self._data._checkConstraints(*constraints)
			return self._data
		raise self._data._buildErrorTypeMismatch("object")
	#

	def vDictN(self,
			*constraints:AbstractConstraint,
		) -> JMDict|None:
		if isinstance(self._data, JMDict):
			self._data._checkConstraints(*constraints)
			return self._data
		if isinstance(self._data, JMValue):
			if self._data._data is None:
				return None
		raise self._data._buildErrorTypeMismatch("object")
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def vListE(self,
			*constraints:AbstractConstraint,
		) -> JMList:
		if isinstance(self._data, JMList):
			self._data._checkConstraints(*constraints)
			return self._data
		raise self._data._buildErrorTypeMismatch("list")
	#

	def vListN(self,
			*constraints:AbstractConstraint,
		) -> JMList|None:
		if isinstance(self._data, JMList):
			self._data._checkConstraints(*constraints)
			return self._data
		if isinstance(self._data, JMValue):
			if self._data._data is None:
				return None
		raise self._data._buildErrorTypeMismatch("list")
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def vStrE(self,
			*constraints:AbstractConstraint,
		) -> str:
		if isinstance(self._data, JMValue):
			return self._data.vStrE(*constraints)
		raise self._data._buildErrorTypeMismatch("string")
	#

	def vStrN(self,
			*constraints:AbstractConstraint,
		) -> str|None:
		if isinstance(self._data, JMValue):
			return self._data.vStrN(*constraints)
		raise self._data._buildErrorTypeMismatch("string")
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def vPathE(self,
			*constraints:AbstractConstraint,
		) -> pathlib.Path:
		if isinstance(self._data, JMValue):
			ret = self._data.vStrE(*constraints)
			return pathlib.Path(ret)
		raise self._data._buildErrorTypeMismatch("string")
	#

	def vPathN(self,
			*constraints:AbstractConstraint,
		) -> pathlib.Path|None:
		if isinstance(self._data, JMValue):
			ret = self._data.vStrN(*constraints)
			if ret is not None:
				return pathlib.Path(ret)
			else:
				return None
		raise self._data._buildErrorTypeMismatch("string")
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def vIntE(self,
			*constraints:AbstractConstraint,
		) -> int:
		if isinstance(self._data, JMValue):
			return self._data.vIntE(*constraints)
		raise self._data._buildErrorTypeMismatch("integer")
	#

	def vIntN(self,
			*constraints:AbstractConstraint,
		) -> int|None:
		if isinstance(self._data, JMValue):
			return self._data.vIntN(*constraints)
		raise self._data._buildErrorTypeMismatch("integer")
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def vFloatE(self,
			*constraints:AbstractConstraint,
		) -> float:
		if isinstance(self._data, JMValue):
			return self._data.vFloatE(*constraints)
		raise self._data._buildErrorTypeMismatch("float")
	#

	def vFloatN(self,
			*constraints:AbstractConstraint,
		) -> float|None:
		if isinstance(self._data, JMValue):
			return self._data.vFloatN(*constraints)
		raise self._data._buildErrorTypeMismatch("float")
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def vNumericE(self,
			*constraints:AbstractConstraint,
		) -> float|int:
		if isinstance(self._data, JMValue):
			return self._data.vNumericE(*constraints)
		raise self._data._buildErrorTypeMismatch("numeric")
	#

	def vNumericN(self,
			*constraints:AbstractConstraint,
		) -> float|int|None:
		if isinstance(self._data, JMValue):
			return self._data.vNumericN(*constraints)
		raise self._data._buildErrorTypeMismatch("numeric")
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def vBoolE(self) -> bool:
		if isinstance(self._data, JMValue):
			return self._data.vBoolE()
		raise self._data._buildErrorTypeMismatch("boolean")
	#

	def vBoolN(self) -> bool|None:
		if isinstance(self._data, JMValue):
			return self._data.vBoolN()
		raise self._data._buildErrorTypeMismatch("boolean")
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def vPrimitiveE(self) -> bool|int|float|str:
		if isinstance(self._data, JMValue):
			return self._data.vPrimitiveE()
		raise self._data._buildErrorTypeMismatch("primitive")
	#

	def vPrimitiveN(self) -> bool|int|float|str|None:
		if isinstance(self._data, JMValue):
			return self._data.vPrimitiveN()
		raise self._data._buildErrorTypeMismatch("primitive")
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def vValueE(self) -> JMValue:
		if isinstance(self._data, JMValue):
			return self._data
		raise self._data._buildErrorTypeMismatch("value")
	#

	def vValueN(self) -> JMValue|None:
		if isinstance(self._data, JMValue):
			if self._data._data is None:
				return None
			return self._data
		raise self._data._buildErrorTypeMismatch("value")
	#

#




class JMList(AbstractJMElement, jk_prettyprintobj.DumpMixin):

	################################################################################################################################
	## Constructor
	################################################################################################################################

	#
	# Constructor method.
	#
	def __init__(self,
			location:JMLocation,
			data:list[AbstractJMElement],
		):
		assert isinstance(data, list)
		for v in data:
			assert isinstance(v, AbstractJMElement)

		super().__init__(location)

		self._data = data
	#

	################################################################################################################################
	## Public Properties
	################################################################################################################################

	@property
	def data(self) -> list[AbstractJMElement]:
		return self._data
	#

	################################################################################################################################
	## Helper Methods
	################################################################################################################################

	def _dumpVarNames(self) -> list[str]:
		return [
			"location",
			"data",
		]
	#

	################################################################################################################################
	## Public Methods
	################################################################################################################################

	def toJSON(self) -> list[int|str|bool|float|None|list|dict]:
		ret = []
		for v in self._data:
			ret.append(v.toJSON())
		return ret
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def __str__(self) -> str:
		s = self._data.__str__()
		return self.__class__.__name__ + "<(" + s[1:-1] + ")>"
	#

	def __repr__(self) -> str:
		s = self._data.__str__()
		return self.__class__.__name__ + "<(" + s[1:-1] + ")>"
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def ensureIsDictE(self) -> JMDict:
		raise self._buildErrorTypeMismatch("object")
	#

	def ensureIsListE(self) -> JMList:
		return self
	#

	def ensureIsValueE(self) -> JMValue:
		raise self._buildErrorTypeMismatch("value")
	#

	def __getitem__(self, index:int) -> None|int|float|bool|str|JMList|JMDict:
		if not isinstance(index, int) or isinstance(index, bool):
			raise TypeError("A list index must be of type 'int'!")

		ret = self._data[index]
		if isinstance(ret, JMValue):
			return ret._data
		assert isinstance(ret, (JMList,JMDict))
		return ret
	#

	def __setitem__(self, index, value):
		raise Exception(self.__class__.__name__ + " classes are read only!")
	#

	def __delitem__(self, index):
		raise Exception(self.__class__.__name__ + " classes are read only!")
	#

	def __len__(self) -> int:
		return self._data.__len__()
	#

	def __contains__(self, value:None|int|float|bool|str|JMValue|JMList|JMDict|list|dict) -> bool:
		valueJSON = None
		bValueJSONCached = False
		if isinstance(value, (JMList,JMDict)):
			valueJSON = value.toJSON()
			bValueJSONCached = True

		if isinstance(value, JMValue):
			value = value._data

		# ----

		for v in self._data:
			if isinstance(v, JMValue):
				if v._data == value:
					return True
			elif isinstance(v, (JMList,JMDict)):
				if bValueJSONCached:
					if v.toJSON() == valueJSON:
						return True
				elif isinstance(value, (list,dict)):
					if v.toJSON() == value:
						return True

		return False
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def _checkConstraints(self,
			*constraints:AbstractConstraint,
		) -> None:
		if self._data is None:
			raise self._buildErrorTypeMismatch("list")
		if constraints:
			constraints = _packConstraints(constraints)
		if constraints:
			errMsg = constraints(self._data)
			if errMsg:
				raise self._buildConstraintViolation(errMsg)
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	#
	# @param	constraints		(optional) These constraints apply to all values of the list.
	#
	def toStrList(self,
			*constraints:AbstractConstraint,
			bAllowNullValues:bool = False,
		) -> list[str|None]:
		ret = []
		mRetrieveValue = JMValue.vStrN if bAllowNullValues else JMValue.vStrE
		if constraints:
			constraints = _packConstraints(constraints)
			for i, v in enumerate(self._data):
				if isinstance(v, JMValue):
					x = mRetrieveValue(v)
					if x is not None:
						errMsg = constraints(x)
						if errMsg:
							raise v._buildConstraintViolationIndexed(i, errMsg)
					ret.append(x)
				else:
					raise v._buildErrorTypeMismatchIndexed(i, "string")
		else:
			for i, v in enumerate(self._data):
				if isinstance(v, JMValue):
					ret.append(mRetrieveValue(v))
				else:
					raise v._buildErrorTypeMismatchIndexed(i, "string")
		return ret
	#

	#
	# @param	constraints		(optional) These constraints apply to all values of the list.
	#
	def toIntList(self,
			*constraints:AbstractConstraint,
			bAllowNullValues:bool = False,
		) -> list[int|None]:
		ret = []
		mRetrieveValue = JMValue.vIntN if bAllowNullValues else JMValue.vIntE
		if constraints:
			constraints = _packConstraints(constraints)
			for i, v in enumerate(self._data):
				if isinstance(v, JMValue):
					x = mRetrieveValue(v)
					if x is not None:
						errMsg = constraints(x)
						if errMsg:
							raise v._buildConstraintViolationIndexed(i, errMsg)
					ret.append(x)
				else:
					raise v._buildErrorTypeMismatchIndexed(i, "integer")
		else:
			for i, v in enumerate(self._data):
				if isinstance(v, JMValue):
					ret.append(mRetrieveValue(v))
				else:
					raise v._buildErrorTypeMismatchIndexed(i, "integer")
		return ret
	#

	#
	# @param	constraints		(optional) These constraints apply to all values of the list.
	#
	def toFloatList(self,
			*constraints:AbstractConstraint,
			bAllowNullValues:bool = False,
		) -> list[float|None]:
		ret = []
		mRetrieveValue = JMValue.vFloatN if bAllowNullValues else JMValue.vFloatE
		if constraints:
			constraints = _packConstraints(constraints)
			for i, v in enumerate(self._data):
				if isinstance(v, JMValue):
					x = mRetrieveValue(v)
					if x is not None:
						errMsg = constraints(x)
						if errMsg:
							raise v._buildConstraintViolationIndexed(i, errMsg)
					ret.append(x)
				else:
					raise v._buildErrorTypeMismatchIndexed(i, "float")
		else:
			for i, v in enumerate(self._data):
				if isinstance(v, JMValue):
					ret.append(mRetrieveValue(v))
				else:
					raise v._buildErrorTypeMismatchIndexed(i, "float")
		return ret
	#

	#
	# @param	constraints		(optional) These constraints apply to all values of the list.
	#
	def toNumericList(self,
			*constraints:AbstractConstraint,
			bAllowNullValues:bool = False,
		) -> list[float|int|None]:
		ret = []
		mRetrieveValue = JMValue.vNumericN if bAllowNullValues else JMValue.vNumericE
		if constraints:
			constraints = _packConstraints(constraints)
			for i, v in enumerate(self._data):
				if isinstance(v, JMValue):
					x = mRetrieveValue(v)
					if x is not None:
						errMsg = constraints(x)
						if errMsg:
							raise v._buildConstraintViolationIndexed(i, errMsg)
					ret.append(x)
				else:
					raise v._buildErrorTypeMismatchIndexed(i, "numeric")
		else:
			for i, v in enumerate(self._data):
				if isinstance(v, JMValue):
					ret.append(mRetrieveValue(v))
				else:
					raise v._buildErrorTypeMismatchIndexed(i, "numeric")
		return ret
	#

	#
	# @param	constraints		(optional) These constraints apply to all values of the list.
	#
	def toPrimitiveList(self,
			*constraints:AbstractConstraint,
			bAllowNullValues:bool = False,
		) -> list[str|float|int|bool|None]:
		ret = []
		mRetrieveValue = JMValue.vPrimitiveN if bAllowNullValues else JMValue.vPrimitiveE
		if constraints:
			constraints = _packConstraints(constraints)
			for i, v in enumerate(self._data):
				if isinstance(v, JMValue):
					x = mRetrieveValue(v)
					if x is not None:
						errMsg = constraints(x)
						if errMsg:
							raise v._buildConstraintViolationIndexed(i, errMsg)
					ret.append(x)
				else:
					raise v._buildErrorTypeMismatchIndexed(i, "primitive")
		else:
			for i, v in enumerate(self._data):
				if isinstance(v, JMValue):
					ret.append(mRetrieveValue(v))
				else:
					raise v._buildErrorTypeMismatchIndexed(i, "primitive")
		return ret
	#

	def toDictList(self,
			bAllowNullValues:bool = False,
		) -> list[JMDict|None]:
		ret = []
		for i, v in enumerate(self._data):
			if isinstance(v, JMDict):
				ret.append(v)
			elif bAllowNullValues and isinstance(v, JMValue) and v._data is None:
				ret.append(None)
			else:
				raise v._buildErrorTypeMismatchIndexed(i, "object")
		return ret
	#

#



class JMDict(AbstractJMElement, jk_prettyprintobj.DumpMixin):

	################################################################################################################################
	## Constructor
	################################################################################################################################

	#
	# Constructor method.
	#
	def __init__(self,
			location:JMLocation,
			data:dict[str,_JMProperty],
		):

		super().__init__(location)
		assert isinstance(data, dict)

		self._data = data
	#

	################################################################################################################################
	## Public Properties
	################################################################################################################################

	@property
	def data(self) -> dict[str,_JMProperty]:
		return self._data
	#

	################################################################################################################################
	## Helper Methods
	################################################################################################################################

	def _dumpVarNames(self) -> list[str]:
		return [
			"location",
			"data",
		]
	#

	################################################################################################################################
	## Public Methods
	################################################################################################################################

	def toJSON(self) -> dict[str,int|str|bool|float|None|list|dict]:
		ret = {}
		for k, v in self._data.items():
			ret[k] = v._data.toJSON()
		return ret
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def __str__(self) -> str:
		s = {
			k:v for k,v in self.itemsv()
		}.__str__()
		return self.__class__.__name__ + "<(" + s[1:-1] + ")>"
	#

	def __repr__(self) -> str:
		s = {
			k:v for k,v in self.itemsv()
		}.__str__()
		return self.__class__.__name__ + "<(" + s[1:-1] + ")>"
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def ensureIsDictE(self) -> JMDict:
		return self
	#

	def ensureIsListE(self) -> JMList:
		raise self._buildErrorTypeMismatch("object")
	#

	def ensureIsValueE(self) -> JMValue:
		raise self._buildErrorTypeMismatch("value")
	#

	def __enter__(self) -> JMDict:
		return self
	#

	def __exit__(self, exception_type, exception_value, exception_traceback):
		pass
	#

	def __len__(self) -> int:
		return self._data.__len__()
	#

	def valuesv(self) -> typing.Iterable[int|float|str|bool|None|JMList|JMDict]:
		for prop in self._data.values():
			assert isinstance(prop, _JMProperty)
			if isinstance(prop._data, JMValue):
				yield prop._data._data
			else:
				yield prop._data
	#

	def values(self) -> typing.Iterable[JMValue|JMList|JMDict]:
		for prop in self._data.values():
			assert isinstance(prop, _JMProperty)
			yield prop._data
	#

	def keys(self) -> typing.Iterable[str]:
		yield from self._data.keys()
	#

	def itemsv(self) -> typing.Iterable[typing.Tuple[str,int|float|str|bool|None|JMList|JMDict]]:
		for key, prop in self._data.items():
			assert isinstance(prop, _JMProperty)
			if isinstance(prop._data, JMValue):
				yield key, prop._data._data
			else:
				yield key, prop._data
	#

	def items(self) -> typing.Iterable[typing.Tuple[str,JMValue|JMList|JMDict]]:
		for key, prop in self._data.items():
			assert isinstance(prop, _JMProperty)
			yield key, prop._data
	#

	def __getitem__(self, key:str) -> JMValue|JMList|JMDict:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			ret = self._data[key]
			assert isinstance(ret, _JMProperty)
			return ret._data
		raise self._buildErrorMissingKey(key)
	#

	def get(self, key:str) -> JMValue|JMList|JMDict|None:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			assert isinstance(prop, _JMProperty)
			return prop._data
		return None
	#

	def getE(self, key:str) -> JMValue|JMList|JMDict:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			assert isinstance(prop, _JMProperty)
			return prop._data
		raise self._buildErrorMissingKey(key)
	#

	def getv(self, key:str) -> int|float|str|bool|None|JMList|JMDict:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			assert isinstance(prop, _JMProperty)
			if isinstance(prop._data, JMValue):
				return prop._data._data
			else:
				return prop._data
		return None
	#

	def __setitem__(self, key, value):
		raise Exception(self.__class__.__name__ + " classes are read only!")
	#

	def __delitem__(self, x):
		raise Exception(self.__class__.__name__ + " classes are read only!")
	#

	def __contains__(self, key:str) -> bool:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		return key in self._data
	#

	def hasNonNull(self, key:str) -> bool:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		v = self._data.get(key)
		if v is None:
			return False

		assert isinstance(v, _JMProperty)

		if v._data is None:
			return False

		if isinstance(v._data, JMValue):
			return v._data._data is not None

		return True
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def _checkConstraints(self,
			*constraints:AbstractConstraint,
		) -> None:
		if self._data is None:
			raise self._buildErrorTypeMismatch("object")
		if constraints:
			constraints = _packConstraints(constraints)
		if constraints:
			errMsg = constraints(self._data)
			if errMsg:
				raise self._buildConstraintViolation(errMsg)
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def getMagicAndVersionE(self, key:str,
			*,
			identifierConstraints:AbstractConstraint|typing.Sequence[AbstractConstraint]|None = None,
			versionConstraints:AbstractConstraint|typing.Sequence[AbstractConstraint]|None = None,
		) -> MagicAndVersionInfo:
		jmMagic = self.getValueE("magic")
		strMagic = jmMagic.vStrE()
		m = re.fullmatch(r"([a-zA-Z_][a-zA-Z0-9_-]*):([0-9]+)", strMagic)
		if not m:
			jmMagic.fail(f"Not a valid magic identifier: {strMagic!r}")

		strMetaName = m.group(1)

		if identifierConstraints:
			if not isinstance(identifierConstraints, AbstractConstraint):
				identifierConstraints = _packConstraints(identifierConstraints)
			if identifierConstraints:
				errMsg = identifierConstraints(strMetaName)
				if errMsg:
					raise self._buildConstraintViolation(errMsg)

		try:
			magicVer = int(m.group(2))
		except Exception as ee:
			jmMagic.fail(f"Not a valid magic identifier: {strMagic!r}")

		if versionConstraints:
			if not isinstance(versionConstraints, AbstractConstraint):
				versionConstraints = _packConstraints(versionConstraints)
			if versionConstraints:
				errMsg = versionConstraints(magicVer)
				if errMsg:
					raise self._buildConstraintViolation(errMsg)

		return MagicAndVersionInfo(strMetaName, magicVer, jmMagic._location)
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def getDictE(self, key:str,
			*constraints:AbstractConstraint,
			defaultValue:JMDict|None = None,
		) -> JMDict:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			return prop.vDictE(*constraints)
		if defaultValue is not None:
			assert isinstance(defaultValue, JMDict)
			return defaultValue
		raise self._buildErrorMissingKey(key)
	#

	def getDictN(self, key:str,
			*constraints:AbstractConstraint,
		) -> JMDict|None:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			return prop.vDictN(*constraints)
		return None
	#

	################################################################################################################################

	def getListE(self, key:str,
			*constraints:AbstractConstraint,
			defaultValue:JMList|None = None,
		) -> JMList:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			return prop.vListE(*constraints)
		if defaultValue is not None:
			assert isinstance(defaultValue, JMList)
			return defaultValue
		raise self._buildErrorMissingKey(key)
	#

	def getListN(self, key:str,
			*constraints:AbstractConstraint,
		) -> JMList|None:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			return prop.vListN(*constraints)
		return None
	#

	################################################################################################################################

	def getPathE(self, key:str,
			*constraints:AbstractConstraint,
			defaultValue:pathlib.Path|str|None = None,
		) -> pathlib.Path:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			return prop.vPathE(*constraints)

		if defaultValue is not None:
			if isinstance(defaultValue, str):
				return pathlib.Path(defaultValue)
			elif isinstance(defaultValue, pathlib.Path):
				return defaultValue
			else:
				raise TypeError("The default value is of type {} but it must be of type 'str' or 'pathlib.Path!".format(type(defaultValue)))

		raise self._buildErrorMissingKey(key)
	#

	def getPathN(self, key:str,
			*constraints:AbstractConstraint,
			defaultValue:pathlib.Path|str|None = None,
		) -> pathlib.Path:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			ret = prop.vPathN(*constraints)			# there is a key but its value might be null
		else:
			ret = None								# no such key

		if ret is None:
			if defaultValue is not None:
				if isinstance(defaultValue, str):
					ret = pathlib.Path(defaultValue)
				elif isinstance(defaultValue, pathlib.Path):
					ret = defaultValue
				else:
					raise TypeError("The default value is of type {} but it must be of type 'str' or 'pathlib.Path!".format(type(defaultValue)))

		return ret
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def getStrE(self, key:str,
			*constraints:AbstractConstraint,
			defaultValue:str|None = None,
		) -> str:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			return prop.vStrE(*constraints)

		if defaultValue is not None:
			assert isinstance(defaultValue, str)
			return defaultValue

		raise self._buildErrorMissingKey(key)
	#

	def getStrN(self, key:str,
			*constraints:AbstractConstraint,
			defaultValue:str|None = None,
		) -> str|None:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			ret = prop.vStrN(*constraints)			# there is a key but its value might be null
		else:
			ret = None								# no such key

		if (ret is None) and (defaultValue is not None):
			ret = defaultValue

		return ret
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def getIntE(self, key:str,
			*constraints:AbstractConstraint,
			defaultValue:int|None = None,
		) -> int:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			return prop.vIntE(*constraints)
		if defaultValue is not None:
			assert isinstance(defaultValue, int)
			return defaultValue
		raise self._buildErrorMissingKey(key)
	#

	def getIntN(self, key:str,
			*constraints:AbstractConstraint,
			defaultValue:int|None = None,
		) -> int|None:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			ret = prop.vIntN(*constraints)			# there is a key but its value might be null
		else:
			ret = None					# no such key

		if (ret is None) and (defaultValue is not None):
			ret = defaultValue

		return ret
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def getFloatE(self, key:str,
			*constraints:AbstractConstraint,
			defaultValue:int|float|None = None,
		) -> float:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			return prop.vFloatE(*constraints)
		if defaultValue is not None:
			assert isinstance(defaultValue, (int,float))
			return float(defaultValue)
		raise self._buildErrorMissingKey(key)
	#

	def getFloatN(self, key:str,
			*constraints:AbstractConstraint,
			defaultValue:int|float|None = None,
		) -> float|None:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			ret = prop.vFloatN(*constraints)		# there is a key but its value might be null
		else:
			ret = None								# no such key

		if (ret is None) and (defaultValue is not None):
			ret = defaultValue

		return ret
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def getBoolE(self,
			key:str,
			defaultValue:bool|None = None,
		) -> bool:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			return prop.vBoolE()
		if defaultValue is not None:
			assert isinstance(defaultValue, bool)
			return defaultValue
		raise self._buildErrorMissingKey(key)
	#

	def getBoolN(self,
			key:str,
			defaultValue:bool|None = None,
		) -> bool|None:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			ret = prop.vBoolN()			# there is a key but its value might be null
		else:
			ret = None					# no such key

		if (ret is None) and (defaultValue is not None):
			ret = defaultValue

		return ret
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def getPrimitiveE(self,
			key:str,
			defaultValue:str|int|float|bool|None = None,
		) -> str|int|float|bool:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			return prop.vPrimitiveE()
		if defaultValue is not None:
			assert isinstance(defaultValue, (str,int,float,bool))
			return defaultValue
		raise self._buildErrorMissingKey(key)
	#

	def getPrimitiveN(self,
			key:str,
			defaultValue:str|int|float|bool|None = None,
		) -> str|int|float|bool|None:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			ret = prop.vPrimitiveN()		# there is a key but its value might be null
		else:
			ret = None					# no such key

		if (ret is None) and (defaultValue is not None):
			ret = defaultValue

		return ret
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def getNumericE(self, key:str,
			*constraints:AbstractConstraint,
			defaultValue:int|float|None = None,
		) -> int|float:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			return prop.vNumericE(*constraints)
		if defaultValue is not None:
			assert isinstance(defaultValue, (int,float))
			return defaultValue
		raise self._buildErrorMissingKey(key)
	#

	def getNumericN(self, key:str,
			*constraints:AbstractConstraint,
			defaultValue:int|float|None = None,
		) -> int|float|None:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			ret = prop.vNumericN(*constraints)			# there is a key but its value might be null
		else:
			ret = None					# no such key

		if (ret is None) and (defaultValue is not None):
			ret = defaultValue

		return ret
	#

	# --------------------------------------------------------------------------------------------------------------------------------

	def getValueE(self, key:str) -> JMValue:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			return prop.vValueE()
		raise self._buildErrorMissingKey(key)
	#

	def getValueN(self, key:str) -> JMValue|None:
		if not isinstance(key, str):
			raise TypeError("A specified key is of type {} but it must be of type 'str'!".format(type(key)))

		if key in self._data:
			prop = self._data[key]
			return prop.vValueN()
		return None
	#

#


