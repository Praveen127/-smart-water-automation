GET_LATEST_READING = '''
SELECT device_id, flow, pressure, timestamp
FROM readings
WHERE device_id = :device_id
ORDER BY timestamp DESC
LIMIT 1
'''
