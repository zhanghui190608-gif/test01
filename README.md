# Minimal HTTP API

## Run the server

```sh
python server.py
```

Optional: specify a different port.

```sh
python server.py 9000
```

## Verify with curl

```sh
curl -i http://localhost:8000/hello
```

Expected response body:

```json
{"message":"新你好"}
```

## Run tests

```sh
bash test_api.sh
```

## Common errors and fixes

- **Port already in use**: stop the process using the port or run on another port.
  ```sh
  lsof -i :8000
  python server.py 9001
  ```
- **Permission denied**: choose a port above 1024.
  ```sh
  python server.py 8000
  ```
- **Command not found**: ensure Python is installed and available on PATH.
  ```sh
  python --version
  ```
