# V3 mode constants, unchanged data fields.
uint8 MOTION_MODE_DUAL_ACKERMAN = 0
uint8 MOTION_MODE_PARALLEL = 1
uint8 MOTION_MODE_SPINNING = 2
uint8 MOTION_MODE_SIDE_SLIP = 4
uint8 MOTION_MODE_PARK = 3

########################################

std_msgs/Header header

# motion state
uint8 motion_mode
