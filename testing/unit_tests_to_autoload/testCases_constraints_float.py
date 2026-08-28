

from jk_testing import *

import jk_json
import jk_jsonmodel




DATA_POSITIVE = jk_jsonmodel.loadModelFromStr("""{
	"aFloat": 1.234,
}""")

DATA_NEGATIVE = jk_jsonmodel.loadModelFromStr("""{
	"aFloat": -1.234,
}""")

DATA_ZERO = jk_jsonmodel.loadModelFromStr("""{
	"aFloat": 0.0,
}""")

DATA_NULL = jk_jsonmodel.loadModelFromStr("""{
	"aFloat": null,
}""")




@TestCase()
def test_minValue_exact(ctx:TestContext):
	v = DATA_POSITIVE.getFloatE("aFloat", jk_jsonmodel.constraints.minValue(1.234))
#

@TestCase()
def test_maxValue_exact(ctx:TestContext):
	v = DATA_POSITIVE.getFloatE("aFloat", jk_jsonmodel.constraints.maxValue(1.234))
#

@TestCase()
def test_minValue_1(ctx:TestContext):
	v = DATA_POSITIVE.getFloatE("aFloat", jk_jsonmodel.constraints.minValue(1))
#

@TestCase(
	RaisesException(Exception),
)
def test_minValue_1e(ctx:TestContext):
	v = DATA_POSITIVE.getFloatE("aFloat", jk_jsonmodel.constraints.minValue(12345))
#

@TestCase()
def test_maxValue_1(ctx:TestContext):
	v = DATA_POSITIVE.getFloatE("aFloat", jk_jsonmodel.constraints.maxValue(12345))
#

@TestCase(
	RaisesException(Exception),
)
def test_maxValue_1e(ctx:TestContext):
	v = DATA_POSITIVE.getFloatE("aFloat", jk_jsonmodel.constraints.maxValue(1))
#

@TestCase()
def test_minValue_justAbove(ctx:TestContext):
	v = DATA_POSITIVE.getFloatE("aFloat", jk_jsonmodel.constraints.minValue(1.233999))
#

@TestCase(
	RaisesException(Exception),
)
def test_minValue_justBelow(ctx:TestContext):
	v = DATA_POSITIVE.getFloatE("aFloat", jk_jsonmodel.constraints.minValue(1.234001))
#

@TestCase()
def test_maxValue_justBelow(ctx:TestContext):
	v = DATA_POSITIVE.getFloatE("aFloat", jk_jsonmodel.constraints.maxValue(1.234001))
#

@TestCase(
	RaisesException(Exception),
)
def test_maxValue_justAbove(ctx:TestContext):
	v = DATA_POSITIVE.getFloatE("aFloat", jk_jsonmodel.constraints.maxValue(1.233999))
#

@TestCase()
def test_minValue_negative(ctx:TestContext):
	v = DATA_NEGATIVE.getFloatE("aFloat", jk_jsonmodel.constraints.minValue(-2))
#

@TestCase(
	RaisesException(Exception),
)
def test_minValue_negativee(ctx:TestContext):
	v = DATA_NEGATIVE.getFloatE("aFloat", jk_jsonmodel.constraints.minValue(-1))
#

@TestCase()
def test_maxValue_negative(ctx:TestContext):
	v = DATA_NEGATIVE.getFloatE("aFloat", jk_jsonmodel.constraints.maxValue(-1))
#

@TestCase(
	RaisesException(Exception),
)
def test_maxValue_negativee(ctx:TestContext):
	v = DATA_NEGATIVE.getFloatE("aFloat", jk_jsonmodel.constraints.maxValue(-2))
#

@TestCase()
def test_minValue_zero(ctx:TestContext):
	v = DATA_ZERO.getFloatE("aFloat", jk_jsonmodel.constraints.minValue(0))
#

@TestCase()
def test_maxValue_zero(ctx:TestContext):
	v = DATA_ZERO.getFloatE("aFloat", jk_jsonmodel.constraints.maxValue(0))
#




@TestCase()
def test_minAndMaxValue(ctx:TestContext):
	v = DATA_POSITIVE.getFloatE(
		"aFloat",
		jk_jsonmodel.constraints.minValue(1),
		jk_jsonmodel.constraints.maxValue(2),
	)
#

@TestCase(
	RaisesException(Exception),
)
def test_minAndMaxValue_maxViolation(ctx:TestContext):
	v = DATA_POSITIVE.getFloatE(
		"aFloat",
		jk_jsonmodel.constraints.minValue(0),
		jk_jsonmodel.constraints.maxValue(1),
	)
#

@TestCase(
	RaisesException(Exception),
)
def test_minAndMaxValue_minViolation(ctx:TestContext):
	v = DATA_POSITIVE.getFloatE(
		"aFloat",
		jk_jsonmodel.constraints.minValue(2),
		jk_jsonmodel.constraints.maxValue(3),
	)
#






@TestCase()
def test_minValue_N(ctx:TestContext):
	v = DATA_POSITIVE.getFloatN("aFloat", jk_jsonmodel.constraints.minValue(1))
#

@TestCase(
	RaisesException(Exception),
)
def test_minValue_Ne(ctx:TestContext):
	v = DATA_POSITIVE.getFloatN("aFloat", jk_jsonmodel.constraints.minValue(12345))
#

@TestCase()
def test_minValue_N_null(ctx:TestContext):
	v = DATA_NULL.getFloatN("aFloat", jk_jsonmodel.constraints.minValue(1))
#

@TestCase()
def test_maxValue_N_null(ctx:TestContext):
	v = DATA_NULL.getFloatN("aFloat", jk_jsonmodel.constraints.maxValue(2))
#







