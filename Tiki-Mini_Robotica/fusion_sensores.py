#Fusión de sensores
def turn_robot(angle_in, timeout=2):
    import math
    KP_THETA = 1.5
    delta_t = 0.1
    r = 0.0659/2
    N = 1200
    alpha = 0.9
    L = 0.2

    encoder_L_prev = robot.get_encoder(robot.MOTOR_LEFT)
    encoder_R_prev = robot.get_encoder(robot.MOTOR_RIGHT)

    yaw_imu_inicial = robot.get_imu()[0]
    yaw_encoder = math.radians(robot.get_imu()[0])
    

    last_time_angle = time.time()
    first_time = time.time()
    while True:
        if time.time() - first_time <= timeout:
            if time.time() - last_time_angle >= delta_t:
                set_point = (angle_in + yaw_imu_inicial) % 360
                yaw_imu = robot.get_imu()[0]
                encoder_L = robot.get_encoder(robot.MOTOR_LEFT)
                encoder_R = robot.get_encoder(robot.MOTOR_RIGHT)
        
                w_R = 2*math.pi*(encoder_R - encoder_R_prev) / (N*delta_t)
                w_L = 2*math.pi*(encoder_L - encoder_L_prev) / (N*delta_t)
                encoder_R_prev = encoder_R
                encoder_L_prev = encoder_L
        
                w = -(r/L)*(w_R - w_L)
                yaw_encoder = yaw_encoder + w*delta_t
                yaw_encoder_grados = math.degrees(yaw_encoder) % 360
        
                yaw_estimated = alpha*yaw_imu + (1-alpha)*yaw_encoder_grados
    
                error = (set_point - yaw_estimated + 180)%360 - 180
                vel_giro = max(-MAX_VEL, min(MAX_VEL,KP_THETA * error))
                robot.clockwise(vel_giro)
                #clear_output(wait=True)
                #print(f"yaw_estimated:{yaw_estimated}")
                last_time_angle = time.time()
        else:
            break
        time.sleep(0.05)