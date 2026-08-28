jk_jsonmodel
=======

Introduction
------------

This python module provides a special parser for JSON files that produces a data model where each value is associated with the location it originated from in the source file. The purpose of this is to simplify instantiation of objects derived from the original JSON data while providing useful error messages if something is wrong.

Information about this module can be found here:

* [github.org](https://github.com/jkpubsrc/python-module-jk-jsonmodel)
* [pypi.python.org](https://pypi.python.org/pypi/jk_jsonmodel)

The problem: JSON doesn't know your application's expectations
------------------------------------------------------------------------

JSON only describes the syntax and basic data types of the data it contains. It does not describe what your application expects that data to look like.

For example, a JSON configuration file may be perfectly valid JSON while still containing invalid application data: a required value might be missing, a string might occur where an integer is expected, or a numeric value might be outside an allowed range. If you edit JSON configuration files by hand you accidently might introduce such errors. The same situation could occur with JSON data received from a REST API or another external source.

Python's standard JSON parser can detect whether the input is valid JSON and will create the corresponding Python data structures. However, once the data has been converted to ordinary Python dictionaries, lists, and values, the connection to the original JSON input is lost.

This becomes a problem when validating the resulting data. If your application expects an integer but encounters a string, you can report that there is a type mismatch, but you don't know exactly where in the original JSON file: Ordinary Python data structures do not track location of values and therefore do not provide any information about where that value originally occurred in the JSON document.

For configuration files that are edited by hand, this information is particularly valuable. Instead of merely reporting that some value is invalid, it is much more useful to tell the user exactly which value needs to be corrected. This is what this module has been designed for.

The solution: JSON data with location-aware validation
------------------------------------------------------------------------

`jk_jsonmodel` parses JSON into a data model closely modeling typical JSON structures in memory, but additionally keeps track of the location of every value in the original JSON document.

Using `jk_jsonmodel` your application can access values through this model while expressing its expectations at the same time. For example, it can request a value as an integer, string, boolean, list, or object. It can also apply constraints such as minimum and maximum values, minimum and maximum string lengths, or regular-expression matching.

If the source JSON data does not match expecations somewhere, `jk_jsonmodel` can automatically generate a readable error message where the error is located in the original JSON document.

This means that an error can point directly to the problematic value instead of merely reporting that something somewhere in the input is invalid.

The result is a simple approach to validating external JSON data: parse the data once, then let the application express its expectations when accessing the values. Because `jk_jsonmodel` preserves the original JSON locations internally, validation errors can provide precise and useful information about where the problem occurred.

Limitations
----------------------

`jk_jsonmodel` is designed primarily for convenience and ease of use, rather than maximum JSON parsing performance.

Unlike Python's standard JSON parser, `jk_jsonmodel` creates a specialized data model that retains location information for values in the original JSON document. This additional information, together with the validation and constraint handling provided by the module, requires more processing and memory.

Consequently, `jk_jsonmodel` will generally be slower and more resource-intensive than a conventional JSON parser such as Python's built-in json module. It is therefore not intended for applications where maximum JSON parsing performance is the primary concern.

The trade-off is developer convenience. `jk_jsonmodel` is intended for situations where simple application code, convenient type and constraint validation, and precise error messages are more important than achieving the lowest possible parsing overhead.

If raw parsing performance is your primary requirement, a conventional JSON parser is likely to be a better choice. If ease of development and useful validation errors are more important, `jk_jsonmodel` may be a good fit.

Installation
----------------------------------------------------------------------------------------

This module can be installed via pip:

```bash
$ pip install jk_jsonmodel
```

How to use this module
----------------------------------------------------------------------------------------

### Select the JSON data you want to load

Let's assume there is some data to be loaded from a JSON file. As an example this data represents contact information:

```json
{
	"name": "John",
	"surname": "Doe",
	"birthday": {
		"month": 5,
		"day": 23
	},
	"phoneNumbers": {
		"home": "+39 123 45678",
		"office": null,
		"cell": "+39 234 56789"
	}
}
```

### Import

First import this module in all files necessary:

`import jk_jsonmodel`

### Write your data classes

Now let's make use of this module and write a set of data classes that form a hierarchy.

Let's start with `ContactDataRecord`:

```python
class ContactDataRecord(object):

	def __init__(self, jData:jk_jsonmodel.JMDict):
		assert isinstance(jData, jk_jsonmodel.JMDict)

		self.name = jData.getStrE("name")
		self.surname = jData.getStrE("surname")
		self.birthday = BirthdayRecord(jData.getDictE("birthday")) if "birthday" in jData else None
		self.phoneNumbers = {}
		for k, v in jData.getDictE("phoneNumbers").items():
			self.phoneNumbers[k] = PhoneNumberRecord(k, v)
```

As you can see the class will receive a `JMDict` object that represents the root node dictionary/object from the JSON file.
In `__init__` all data is retrieved using specialized methods and data get's converted to instances of `BirthdayRecord` and `PhoneNumberRecord` as needed.

Now for class `BirthdayRecord`:

```python
class BirthdayRecord(object):

	def __init__(self, jData:jk_jsonmodel.JMDict):
		assert isinstance(jData, jk_jsonmodel.JMDict)

		self.month = jData.getIntE("month")
		self.day = jData.getIntE("day")
		self.year = jData.getIntN("year")
```

As you can see this is straight forward. We simply retrieve the values.
Please note that there are convenience methods ending with `E` and `N` such as these:

* `getBoolE(..)`
* `getBoolN(..)`
* `getIntE(..)`
* `getIntN(..)`
* `getStrE(..)`
* `getStrN(..)`
* ...

And so on. These methods differ in a single aspect only:

* `E` means the value is expected to exist and must not be `null`.
* `N` means the value may be absent or `null`,  and returns `None` in either case.

This naming convention allows you to see immediately if a JSON object property is required or if it is optional.

Now for class `PhoneNumberRecord`:

```python
class PhoneNumberRecord(object):

	def __init__(self, key:str, value:jk_jsonmodel.JMValue):
		assert isinstance(key, str)
		assert isinstance(value, jk_jsonmodel.JMValue)

		self.key = key
		self.value = value.vStrN()
```

Same thing here with methods ending with `E` or `N`.
However, this data class will receive an instance of `JMValue` for `value` even if there is a `null` in the JSON file.
In such a situation `JMValue` will contain `null` as data while still maintaining the location information of the token `null`.
But because of this here `value.vStrN()` is used to retrieve the value as a string (if it is not `null`).

### Write the main code to load the data

Now for the main part that loads the data:

```python
jData = jk_jsonmodel.loadDictModelFromFile("somedata.json")
theModel = ContactDataRecord(jData)
```

The first step is to load the JSON into an instance of `JMDict`.
As we know that the JSON file should contain a JSON object we safely can call `loadDictModelFromFile(..)`.

The next step then is to convert the raw data into our data model.
This is done by passing the `JMDict` instance to the constructor method of `ContactDataRecord` as this
constructor method has been designed specifically in the way of processing the raw data.

The result is an initialized `ContactDataRecord` object with nested subobjects of type `PhoneNumerRecord` and `BirthdayRecord`.

### What if something is wrong?

Now let's asume that there is something wrong with the data. We might find a `float` value instead of an `int` here:

```JSON
"birthday": {
	"month": 5.0,
	"day": 23
},
```

In this case the parser will emit the following error message:

> Exception: Expecting value at 'birthday.month' to be an integer (somedata.json:4:3)

### Add constraints to validate values

Checking the type of a value is often not enough. In many cases the application also expects a value to satisfy additional requirements. For example, a month must be between 1 and 12, a string might have a maximum length, or a string might have to match a particular regular expression.

`jk_jsonmodel` supports such requirements through constraints that can be passed to the value retrieval methods.

For example, the `BirthdayRecord` class can ensure that the month is within the valid range:

```python
class BirthdayRecord(object):

	def __init__(self, jData:jk_jsonmodel.JMDict):
		assert isinstance(jData, jk_jsonmodel.JMDict)

		self.month = jData.getIntE(
			"month",
			jk_jsonmodel.constraints.minValue(1),
			jk_jsonmodel.constraints.maxValue(12),
		)
		self.day = jData.getIntE(
			"day",
			jk_jsonmodel.constraints.minValue(1),
			jk_jsonmodel.constraints.maxValue(31),
		)
		self.year = jData.getIntN("year")
```

The first two arguments passed to `getIntE()` are constraints. The value must satisfy all supplied constraints. If one of them is violated, `jk_jsonmodel` raises an exception that identifies the problematic value and its location in the original JSON document.

For example, if the JSON contains:

```JSON
"birthday": {
	"month": 15,
	"day": 23
}
```

The value is a valid integer, but it does not satisfy the `maxValue(12)` constraint. An appropriate error will identify `birthday.month` as the location of the constraint violation.

This allows the data classes to express the expected structure and requirements of the input data directly where the values are retrieved. The resulting application code therefore serves both as data conversion and as a concise description of the expected JSON data model.

Constraints are available for different types of values:

* `int`
	* `minValue(...)` — requires the integer value  to be greater than or equal to a specified minimum value.
	* `maxValue(...)` — requires the integer value to be less than or equal to a specified maximum value.
	* `valueIn(...)` — requires the integer value  to be contained in the specified set or collection of allowed values.
	* `tcpPort()` — requires the integer value  to be a valid TCP port number (1 through 65535).
* `float`
	* `minValue(...)` — requires the floating-point value to be greater than or equal to a specified minimum value.
	* `maxValue(...)` — requires the floating-point value to be less than or equal to a specified maximum value.
	* `valueIn(...)` — requires the floating-point value to be contained in the specified set or collection of allowed values.
* `str`
	* `minLength(...)` — requires the string to contain at least a specified number of characters.
	* `maxLength(...)` — requires the string to contain no more than a specified number of characters.
	* `matchRegEx(...)` — requires the complete string to match a specified regular expression (using `re.fullmatch()`.
	* `valueIn(...)` — requires the string to be contained in the specified set or collection of allowed values.
	* `absPOSIXPath()` — requires the string to be an absolute POSIX path.
	* `absWindowsPath()` — requires the string to be an absolute Windows path, optionally allowing UNC paths.
	* `ip4Address()` — requires the string to be a valid IPv4 address.
	* `ip6Address()` — requires the string to be a valid IPv6 address.
	* `ipAddress()` — requires the string to be either a valid IPv4 or IPv6 address.
	* `hostName()` — requires the string to be a valid hostname.
	* `hostNameOrIP4Address()` — requires the string to be either a valid hostname or IPv4 address.
	* `hostNameOrIP6Address()` — requires the string to be either a valid hostname or IPv6 address.
	* `hostNameOrIPAddress()` — requires the string to be either a valid hostname, IPv4 address, or IPv6 address.
* `bool`
	* `valueIn(...)` — requires the value to be contained in the specified set or collection of allowed values.

There are also constraints that apply to JSON objects and arrays:

* `JMDict` (corresponds to a JSON object)
	* `minSize(...)` — requires the object to contain at least the specified number of properties.
	* `maxSize(...)` — requires the object to contain at most the specified number of properties.
* `JMList` (corresponds to a JSON list)
	* `minSize(...)` — requires the list to contain at least the specified number of elements.
	* `maxSize(...)` — requires the list to contain at most the specified number of elements.

### Combining constraints

Multiple constraints can be specified when retrieving a value. All specified constraints must be satisfied.

For example:

```python
port = jData.getIntE(
    "port",
    jk_jsonmodel.constraints.minValue(1),
    jk_jsonmodel.constraints.maxValue(65535),
)
```

This requires port to be an `int` between `1` and `65535`.

Of course this logic could be replaced by this:

```python
port = jData.getIntE(
    "port",
    jk_jsonmodel.constraints.tcpPort(1),
)
```

### Optional: Pretty print the instantiated data model (using jk_prettyprintobj)

If we would now add some `jk_prettyprintobj` suggar we can visualize the resulting data model quite easily by dumping it to STDOUT. Example:

```
<ContactDataRecord(
        name = 'John'
        surname = 'Doe'
        birthday = <BirthdayRecord(
                month = 5
                day = 23
                year = (null)
        )>
        phoneNumbers = {
                'home' : <PhoneNumberRecord(
                        key = 'home'
                        phoneNumber = '+39 123 45678'
                )>,
                'office' : <PhoneNumberRecord(
                        key = 'office'
                        phoneNumber = (null)
                )>,
                'cell' : <PhoneNumberRecord(
                        key = 'cell'
                        phoneNumber = '+39 234 56789'
                )>,
        }
)>
```

For more details about `jk_prettyprintobj` have a look at the example file(s) and the following URLs:

* [github.org](https://github.com/jkpubsrc/python-module-jk-prettyprintobj)
* [pypi.python.org](https://pypi.python.org/pypi/jk_prettyprintobj)

Author(s)
-------------------

* Jürgen Knauth: pubsrc@binary-overflow.de

License
-------

This software is provided under the following license:

* Apache Software License 2.0



