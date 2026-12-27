# Delta Labs supervised development station

Chapter 1 continues here after the solo OQUAKE relay. Ordinary builds cannot advance the station controls. Public remote play still needs an authoritative server model.

## Operator setup

Use an isolated operator-controlled development host with the matching WEB4 worker. Do not ship this build to players or mount the private directory on a player machine. Keep the process, console, filesystem and all command line arguments under operator control. Disable unreviewed mods, recording, save loading and local console access. Offer game input only. End the process between players. Never use this for an unattended kiosk.

1. Configure the ODOOM build with -DODOOM_DELTA_HOST_DIR pointing at the absolute OASIS Omniverse/OGames/RankedHost path in OASIS. Only that build includes the station adapter.
2. Generate the original room with python -B build_delta.py Delta.pk3. Use the compatible game data already installed on the station.
3. Set OASIS_RANKED_ROUNDS to the private local worker folder. Start the supervised copy with -file Delta.pk3 +map OWDELTA. Use a fresh solo session. Each linked seat lasts up to 30 minutes.
4. With a test avatar that has escaped the OQUAKE relay, follow the sequence below. Verify the story again after restarting the station. No saved games or demos are supported.

## Player steps

Use the blue door. On your phone open The Story, Next Steps, Link Game. Enter your own private code within two minutes. The station confirms the link automatically. Use the door to show the code again if the prompt fades.

Use the door to send a signal. Wait for the Second Signal prompt. On your phone open Second Signal. Finish the rescue and get the Blue Access Card. Use the blue door to spend it. When you see Card accepted, open the door and walk through to the green generator. Use the generator once to restore the signal. When you see Signal restored, use it again to leave. Read the ending on your phone.

If you lose the signal, ask the operator to restart and link again. You can resume from the last saved step. An ordinary blue key cannot replace the rescue card.
