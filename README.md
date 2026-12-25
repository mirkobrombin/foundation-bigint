# bigint

Whole numbers of any size for Foundation programs.

- `Parse`, `ParseIn`, `FromI64`, `FromU64` and `FromBytes` make an `Int`. `Text`, `TextIn`, `AsI64`,
  `AsU64` and `Bytes` turn it back. Bases go from 2 to 36.
- `Add`, `Sub`, `Mul`, `Divide`, `Mod`, `Power`, `Sqrt`, `Negate`, `Abs` and `Compare` compute. Each
  returns a new number.
- `And`, `Or`, `Xor`, `Not`, `ShiftLeft`, `ShiftRight`, `Bit` and `Bits` work on the bits, in two's
  complement below zero.
- `Gcd`, `InverseMod` and `PowerMod` serve number theory. `IsPrime` and `NextPrime` find primes with
  the test of Baillie, Pomerance, Selfridge and Wagstaff.

Large products take the way of Karatsuba, and powers with an odd modulus that of Montgomery. Division
and decimal digits take time with the square of the size. The time also depends on the numbers, so do
not compute with secrets: use `crypto` for that.

## Use

```
dependency bigint ^0.1.0 registry foundation
```

```foundation
import bigint

fn factorial(count u64) String {
    var out = bigint.FromU64(1)
    var at u64 = 2
    while at <= count {
        out = out.Mul(bigint.FromU64(at))
        at += 1
    }
    out.Text()
}

fn isDivisible(value String, by i64) bool {
    const number = bigint.Parse(value) else {
        return false
    }
    number.Mod(bigint.FromI64(by)).IsZero()
}
```

The tests compare with numbers that Python computed, up to 12800 bits, with digits that lean towards
the edges where carries happen. `gen/main.py` writes them.

## License

MIT OR Apache-2.0.
