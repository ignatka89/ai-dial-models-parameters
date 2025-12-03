from task.app.main import run

# TODO:
#  Try the `temperature` parameter that controls the randomness of the output. It's a parameter for balancing creativity
#        and determinism. Range: 0.0 to 2.0, Default: 1.0
#  User massage: Describe the sound that the color purple makes when it's angry

run(
    deployment_name='gpt-4o',
    print_only_content=True,
    temperature=0.7,  # Temperature in range 0.0 to 1.0 (0.7 = balanced creativity)
    # Try different values to see the difference:
    # - temperature=0.0 (deterministic, less creative)
    # - temperature=0.5 (moderate creativity)
    # - temperature=1.0 (default, balanced)
    # - temperature=2.0 (maximum creativity, very random)
    # (Optional) Try temperature=2.1 to see what happens (may cause errors as it's outside the valid range)
)