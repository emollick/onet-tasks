Exports for the Schedule B answer
Pulled Monday 2026-10-12, 06:00 ET.  Noah Yoshida

alarm_log.csv      Whole table. One row per message taken in by the gateway.
  received_at      gateway time, UTC
  boot, seq        boot = the controller's cold-start count. seq = message count since that cold
                   start, begins at 1. ALARM and CLEAR both use it. Nothing else does.
  msg              ALARM or CLEAR
  raised_at        controller time, UTC. ALARM: when the controller raised the alarm, which is
                   after its input delay ran out. CLEAR: when the condition ended.
                   Controllers set their clock from the gateway. After a cold start with a dead
                   clock battery they read 2000-01-01 until the next check-in.
  incident_id      set by the gateway. Blank if the message matched no open incident.
  Controllers resend a message until the gateway answers, so the same message can be in here more
  than once.

dial_attempts.csv  Whole table. One row per call the dispatcher started. Server local time (Eastern).
  contact_no       1, 2 or 3 on the farm's list
  pass_no          1 = first time through the list, 2 = second
  queued_at        when the call became due
  started_at       when the dispatcher took it off the queue
  outcome          ACK         answered, 1 pressed
                   NO_ACK      answered, nothing pressed (voicemail lands here)
                   NO_ANSWER   rang out
                   BUSY        busy signal
                   FAILED      call did not set up
  ack_at           time of the keypress

trunk_cdr.csv      From the carrier portal. Every call sent to trunk group WIREGRASS-RAL-01, alarm
                   calls and desk calls, from the cutover on 2026-03-24. UTC.
  client_ref       our call_ref. Blank on desk calls.
  invite_utc       call reached the carrier
  ring_utc         far end started ringing. Blank if it never rang.
  end_utc          line released
  sip_code         final code
  There are no call records from the old PRI. That carrier closed the account.

farms.csv          Current table, active and cancelled. premises_id is the state premises number.
houses.csv         One row per controller. Delays are the settings in the controller.
                   heartbeat_min = check-in interval.

dispatcher.yaml    Production settings, copied the same morning.
CHANGELOG.md       Release notes back to r39.
loadtest_*         September test. Rows and my summary.

harpers_ford_growers.xlsx and Schedule_B_Service_Requirements.pdf are as received from
Harpers Ford.
