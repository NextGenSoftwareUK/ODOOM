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

The chapter count matches Next Steps on the phone. Linking after the escape shows 5/8. The signal, accepted card and generator advance it to 6/8, 7/8 and 8/8. A denied card leaves it at 6/8.

Use the door to send a signal. Wait for the Second Signal prompt. On your phone open Second Signal. Finish the rescue and get the Blue Access Card. Use the blue door to spend it. When you see Card accepted, open the door and walk through to the green generator. Use the generator once to restore the signal. When you see Signal restored, use it again to leave. Read the ending on your phone.

If you lose the signal, ask the operator to restart and link again. You can resume from the last saved step. An ordinary blue key cannot replace the rescue card.

## Supervised ODOOM sprint

Use the private Delta host build and spool on a locked operator station with cheats, mods, console access and save loading unavailable to players. Set OASIS_RANKED_ODOOM_MAP to one exact solo map name other than OWDELTA. Leave it unset for practice. Start a fresh level per player. The operator must keep the player at the start until linked.

Open Sprints → Link Game → ODOOM on an eligible phone and enter the station code within two minutes. The station starts a minute on confirmation. Only direct player monster kills count, once per spawn, up to 4,096. Stay on the map until submission. Leaving early cancels the run. The worker records the result separately from the story. This requires supervision and is unsuitable for public client distribution.
