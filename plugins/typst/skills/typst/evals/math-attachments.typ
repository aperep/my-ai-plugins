// These seven forms all compile. Check binding, not merely syntax.
#let sub = $X_v(g)$.body
#assert.eq(sub.func(), math.attach)
#assert.eq(sub.b, $v(g)$.body)
#let separated = $X_v (g)$.body.children
#assert.eq(separated.first().b, $v$.body)
#assert.eq(separated.last(), $(g)$.body)
#let sup = $D_0^n(x)$.body
#assert.eq(sup.func(), math.attach)
#assert.eq(sup.t, $n(x)$.body)
#let separated-sup = $D_0^n (x)$.body.children
#assert.eq(separated-sup.first().t, $n$.body)
#assert.eq(separated-sup.last(), $(x)$.body)
// Numeric and explicitly grouped controls.
#let numeric = $D_0^2(x)$.body.children
#assert.eq(numeric.first().t, $2$.body)
#assert.eq(numeric.last(), $(x)$.body)
#assert.eq($X_(v(g))$.body, sub)
#assert.eq($frac(a,b)$.body.func(), math.frac)
$X_v(g)$

$X_v (g)$

$D_0^n(x)$

$D_0^n (x)$

$D_0^2(x)$

$X_(v(g))$

$frac(a,b)$
