

from jk_testing import *

import jk_json
import jk_jsonmodel




DATA = jk_jsonmodel.loadModelFromStr("""{
	"anInt": 1234,
}""")




@TestCase()
def test_minValue_1(ctx:TestContext):
	v = DATA.getIntE("anInt", jk_jsonmodel.constraints.minValue(1))
#

@TestCase(
	RaisesException(Exception),
)
def test_minValue_1e(ctx:TestContext):
	v = DATA.getIntE("anInt", jk_jsonmodel.constraints.minValue(12345))
#

@TestCase()
def test_minValue_equal(ctx:TestContext):
	v = DATA.getIntE("anInt", jk_jsonmodel.constraints.minValue(1234))
#

@TestCase(
	RaisesException(Exception),
)
def test_minValue_oneBelow(ctx:TestContext):
	v = DATA.getIntE("anInt", jk_jsonmodel.constraints.minValue(1235))
#

@TestCase()
def test_minValue_oneAbove(ctx:TestContext):
	v = DATA.getIntE("anInt", jk_jsonmodel.constraints.minValue(1233))
#


@TestCase()
def test_maxValue_1(ctx:TestContext):
	v = DATA.getIntE("anInt", jk_jsonmodel.constraints.maxValue(12345))
#

@TestCase(
	RaisesException(Exception),
)
def test_maxValue_1e(ctx:TestContext):
	v = DATA.getIntE("anInt", jk_jsonmodel.constraints.maxValue(1))
#

@TestCase()
def test_maxValue_equal(ctx:TestContext):
	v = DATA.getIntE("anInt", jk_jsonmodel.constraints.maxValue(1234))
#

@TestCase(
	RaisesException(Exception),
)
def test_maxValue_oneBelow(ctx:TestContext):
	v = DATA.getIntE("anInt", jk_jsonmodel.constraints.maxValue(1233))
#

@TestCase()
def test_maxValue_oneAbove(ctx:TestContext):
	v = DATA.getIntE("anInt", jk_jsonmodel.constraints.maxValue(1235))
#


@TestCase()
def test_minValue_zero(ctx:TestContext):
	v = DATA.getIntE("anInt", jk_jsonmodel.constraints.minValue(0))
#

@TestCase()
def test_minValue_negative(ctx:TestContext):
	v = DATA.getIntE("anInt", jk_jsonmodel.constraints.minValue(-100))
#

@TestCase(
	RaisesException(Exception),
)
def test_maxValue_zero(ctx:TestContext):
	v = DATA.getIntE("anInt", jk_jsonmodel.constraints.maxValue(0))
#

@TestCase(
	RaisesException(Exception),
)
def test_maxValue_negative(ctx:TestContext):
	v = DATA.getIntE("anInt", jk_jsonmodel.constraints.maxValue(-100))
#


@TestCase()
def test_minValue_integer(ctx:TestContext):
	v = DATA.getIntE("anInt", jk_jsonmodel.constraints.minValue(1234))
#

@TestCase()
def test_maxValue_integer(ctx:TestContext):
	v = DATA.getIntE("anInt", jk_jsonmodel.constraints.maxValue(1234))
#


@TestCase()
def test_minValue_maxValue_bothPass(ctx:TestContext):
	v = DATA.getIntE(
		"anInt",
		jk_jsonmodel.constraints.minValue(1000),
		jk_jsonmodel.constraints.maxValue(2000),
	)
#

@TestCase(
	RaisesException(Exception),
)
def test_minValue_fails(ctx:TestContext):
	v = DATA.getIntE(
		"anInt",
		jk_jsonmodel.constraints.minValue(2000),
		jk_jsonmodel.constraints.maxValue(3000),
	)
#

@TestCase(
	RaisesException(Exception),
)
def test_maxValue_fails(ctx:TestContext):
	v = DATA.getIntE(
		"anInt",
		jk_jsonmodel.constraints.minValue(1000),
		jk_jsonmodel.constraints.maxValue(1200),
	)
#

@TestCase()
def test_minValue_maxValue_bothEqual(ctx:TestContext):
	v = DATA.getIntE(
		"anInt",
		jk_jsonmodel.constraints.minValue(1234),
		jk_jsonmodel.constraints.maxValue(1234),
	)
#

@TestCase(
	RaisesException(Exception),
)
def test_minValue_maxValue_conflicting(ctx:TestContext):
	v = DATA.getIntE(
		"anInt",
		jk_jsonmodel.constraints.minValue(2000),
		jk_jsonmodel.constraints.maxValue(1000),
	)
#






