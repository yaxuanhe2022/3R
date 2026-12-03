# my_backend package

This is a package called my_backend. You can use
[Github-flavored Markdown](https://guides.github.com/features/mastering-markdown/)
to write your content.


## Release v0.1.0

A command-line tool for calculating descriptive statistics.

Docker Hub: https://hub.docker.com/r/yaxuanhe/my_backend

### Run with Docker

Pull the image:

```bash
docker pull yaxuanhe/my_backend:0.1.0
```

Calculate descriptive statistics:

```bash
docker run --rm yaxuanhe/my_backend:0.1.0 --numbers "1,2,3"
```

### Expected output

```text
Count: 3
Mean: 2.00
Median: 2.00
Std: 1.00
Min: 1.00
Max: 3.00
Variance: 1.00
```

### Supported platforms

- linux/amd64
- linux/arm64

### Testing

- Unit tests: 13 passed
- Integration tests: 4 passed
- Unit test coverage: 89%
