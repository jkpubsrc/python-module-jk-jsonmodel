

from jk_testing import *

import jk_json
import jk_jsonmodel




DATA = jk_jsonmodel.loadModelFromStr("""{
	"aStr": "abc",
}""")




DATA = jk_jsonmodel.loadModelFromStr("""{
	"aStr": "abc",
}""")




@TestCase()
def test_minLength_1(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.minLength(1))
#

@TestCase(
	RaisesException(Exception),
)
def test_minLength_1e(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.minLength(123))
#

@TestCase()
def test_minLength_equal(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.minLength(3))
#

@TestCase(
	RaisesException(Exception),
)
def test_minLength_oneAbove(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.minLength(4))
#

@TestCase()
def test_minLength_oneBelow(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.minLength(2))
#

@TestCase()
def test_minLength_zero(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.minLength(0))
#

@TestCase(
	RaisesException(AssertionError),
)
def test_minLength_negative(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.minLength(-1))
#


@TestCase()
def test_maxLength_1(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.maxLength(123))
#

@TestCase(
	RaisesException(Exception),
)
def test_maxLength_1e(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.maxLength(1))
#

@TestCase()
def test_maxLength_equal(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.maxLength(3))
#

@TestCase(
	RaisesException(Exception),
)
def test_maxLength_oneBelow(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.maxLength(2))
#

@TestCase()
def test_maxLength_oneAbove(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.maxLength(4))
#

@TestCase(
	RaisesException(Exception),
)
def test_maxLength_zero(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.maxLength(0))
#

@TestCase(
	RaisesException(AssertionError),
)
def test_maxLength_negative(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.maxLength(-1))
#


@TestCase()
def test_regex_1(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.matchRegEx("a.+"))
#

@TestCase(
	RaisesException(Exception),
)
def test_regex_1e(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.matchRegEx("x.+"))
#

@TestCase()
def test_regex_exactMatch(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.matchRegEx("abc"))
#

@TestCase(
	RaisesException(Exception),
)
def test_regex_exactMismatch(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.matchRegEx("abd"))
#

@TestCase(
	RaisesException(Exception),
)
def test_regex_prefixOnly(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.matchRegEx("a"))
#

@TestCase(
	RaisesException(Exception),
)
def test_regex_suffixOnly(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.matchRegEx("bc"))
#

@TestCase()
def test_regex_characterClass(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.matchRegEx("[a-z]+"))
#

@TestCase()
def test_regex_anchored(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.matchRegEx("^abc$"))
#

@TestCase(
	RaisesException(Exception),
)
def test_regex_empty(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.matchRegEx(""))
#

@TestCase()
def test_regex_matchesEmptyPart(ctx:TestContext):
	v = DATA.getStrE("aStr", jk_jsonmodel.constraints.matchRegEx("a.*"))
#


@TestCase()
def test_minLength_maxLength_bothPass(ctx:TestContext):
	v = DATA.getStrE(
		"aStr",
		jk_jsonmodel.constraints.minLength(2),
		jk_jsonmodel.constraints.maxLength(5),
	)
#

@TestCase(
	RaisesException(Exception),
)
def test_minLength_fails(ctx:TestContext):
	v = DATA.getStrE(
		"aStr",
		jk_jsonmodel.constraints.minLength(4),
		jk_jsonmodel.constraints.maxLength(5),
	)
#

@TestCase(
	RaisesException(Exception),
)
def test_maxLength_fails(ctx:TestContext):
	v = DATA.getStrE(
		"aStr",
		jk_jsonmodel.constraints.minLength(2),
		jk_jsonmodel.constraints.maxLength(2),
	)
#

@TestCase()
def test_minLength_maxLength_bothEqual(ctx:TestContext):
	v = DATA.getStrE(
		"aStr",
		jk_jsonmodel.constraints.minLength(3),
		jk_jsonmodel.constraints.maxLength(3),
	)
#

@TestCase()
def test_minLength_regex_bothPass(ctx:TestContext):
	v = DATA.getStrE(
		"aStr",
		jk_jsonmodel.constraints.minLength(2),
		jk_jsonmodel.constraints.matchRegEx("a.+"),
	)
#

@TestCase(
	RaisesException(Exception),
)
def test_minLength_regex_minLengthFails(ctx:TestContext):
	v = DATA.getStrE(
		"aStr",
		jk_jsonmodel.constraints.minLength(4),
		jk_jsonmodel.constraints.matchRegEx("a.+"),
	)
#

@TestCase(
	RaisesException(Exception),
)
def test_minLength_regex_regexFails(ctx:TestContext):
	v = DATA.getStrE(
		"aStr",
		jk_jsonmodel.constraints.minLength(2),
		jk_jsonmodel.constraints.matchRegEx("x.+"),
	)
#

@TestCase()
def test_minLength_maxLength_regex_allPass(ctx:TestContext):
	v = DATA.getStrE(
		"aStr",
		jk_jsonmodel.constraints.minLength(2),
		jk_jsonmodel.constraints.maxLength(5),
		jk_jsonmodel.constraints.matchRegEx("a.+"),
	)
#

@TestCase(
	RaisesException(Exception),
)
def test_minLength_maxLength_conflicting(ctx:TestContext):
	v = DATA.getStrE(
		"aStr",
		jk_jsonmodel.constraints.minLength(4),
		jk_jsonmodel.constraints.maxLength(2),
	)
#





