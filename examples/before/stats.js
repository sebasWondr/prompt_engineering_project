function calc(items, t) {
  let r = 0
  for (let i = 0; i < items.length; i++) {
    if (t == 'sum') {
      r += items[i]
    } else if (t == 'avg') {
      r += items[i]
    } else if (t == 'max') {
      if (i == 0) r = items[i]
      if (items[i] > r) r = items[i]
    } else if (t == 'min') {
      if (i == 0) r = items[i]
      if (items[i] < r) r = items[i]
    }
  }
  if (t == 'avg') r = r / items.length
  return r
}

function fmt(v, t) {
  if (t == 'currency') return '$' + v.toFixed(2)
  if (t == 'percent') return (v * 100).toFixed(1) + '%'
  return v.toString()
}

function go(data) {
  const s = calc(data, 'sum')
  const a = calc(data, 'avg')
  const mx = calc(data, 'max')
  const mn = calc(data, 'min')
  console.log('sum: ' + fmt(s, 'currency'))
  console.log('avg: ' + fmt(a, 'currency'))
  console.log('max: ' + fmt(mx, 'currency'))
  console.log('min: ' + fmt(mn, 'currency'))
}

go([10.5, 3.2, 7.8, 22.0, 5.5])
