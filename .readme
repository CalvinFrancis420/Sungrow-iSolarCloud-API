# Sungrow iSolarCloud V1 User API

Examples and reference data for building third-party applications that retrieve plant and device data from the Sungrow iSolarCloud V1 User API. This repository is intended for solar professionals, EPCs, asset managers, and analysts.

The examples cover the user API flow without `02Auth`:

1. Authenticate with the login request and obtain the refresh token needed for API access.
2. Use the token and device system key to request selected measuring points over a time range.

## Repository contents

- `Login_request` — reserved for the login request used to obtain the refresh token. Add the appropriate account credentials and deployment-specific request details securely; this file is currently empty.
- `Pull_data_points.py` — Python example calling `getDevicePointMinuteDataList` on the Hong Kong gateway. It shows the request headers and payload shape, parses the returned device data, and writes the result to `testdata.json`.
- `query_list.csv` — measuring-point IDs, names, and units to help select values for the `points` request field.
- `.envExample` — placeholder for environment configuration; currently empty.

## Prerequisites

- Python 3
- Access to an iSolarCloud account and the required API credentials, app key, and device/system keys
- Python packages `requests` and `python-dotenv`

Install the packages with:

```sh
python -m pip install requests python-dotenv
```

Create a `.env` file in the project directory and set the app key and secret used by the script:

```dotenv
SUNGROW_APP_KEY=your_app_key
SUNGROW_SECRET_KEY=your_secret_key
```

Keep credentials and tokens private. Do not commit real credentials, refresh tokens, or account data to source control.

## Pulling device data

After obtaining the token through the login flow, configure `Pull_data_points.py` for your account and request:

- Set the request's token header to the valid token value required by the API.
- Replace `InsertSystemDeviceKeysHere` with the target device/system key in both `ps_key_list` and the result lookup.
- Set `start_time_stamp` and `end_time_stamp` in `YYYYMMDDHHMMSS` format.
- Choose the desired measuring point IDs in `points` using `query_list.csv`.
- Set the minute interval and other request options as appropriate for your use case.

Run the example with:

```sh
python Pull_data_points.py
```

The script prints the HTTP status and response, then writes the selected device data to `testdata.json`. Review API responses and handle authentication expiry, request errors, missing result keys, and rate limits in applications built from this example.

## Notes

This repository is a starting point, not a complete production client. Confirm endpoint availability, permissions, request fields, token lifecycle, and applicable API limits for your iSolarCloud account and region. The sample contains illustrative timestamps, point IDs, and a placeholder system key; replace them with values valid for your installation.
