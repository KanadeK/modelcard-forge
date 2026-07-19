# Benchmark

Run `Measure-Command { modelcard-forge generate examples/complete -o benchmark-output }`
on the release candidate after installing dependencies. The bundled sample has two
metric slices, a 2×2 confusion matrix, and four evidence files. Record the machine and
result for each release; the acceptance constraint is a reasonable interactive CLI run,
not a fabricated fixed number.
