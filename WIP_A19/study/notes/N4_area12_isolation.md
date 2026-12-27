# N4 area 12: test isolation (5 files, 39 selected tests; read in full with helpers)
## Findings
none in the manifest
## Files
T|test_no_outbound_network_from_tests.py|6|the guards of tests/conftest.py|Both forms of connection refused, local allowed. L59 lets the real sender try and shows that it is stopped. L95 searches production code for two names only.
T|test_no_real_data_store_from_tests.py|9|the guards of tests/conftest.py|Five path forms of the real folder refused. L81 opens and deletes a probe file in the real `data_store` folder, by design. Only `sqlite3.connect` is covered.
T|test_real_artifact_dir_guard.py|11|the guards of tests/conftest.py|Writing to `logs` and `reports` refused by `open`, append and `Path.write_text`; reading allowed. L119 compares function names.
T|test_sentinel_isolation.py|3|the real sentinel writer and the guard|If the guard failed, L34 would itself write a real alert file.
T|test_instance_lock.py|10|the real lock with a second real process and fixed local ports|Strong for one machine. Fixed ports (59321-59326) can be taken by another program; the comments tell of earlier unreliable runs.
