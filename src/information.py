def get_state(own_previous_action, rival_previous_action, monitoring, n_actions) : 

    """
    Return the state observed by a firm 

    without monitoring : own previous action
    with monitoring : own and rival previous action
    """

    if monitoring : 
        return own_previous_action * n_actions + rival_previous_action

    return own_previous_action



if __name__ == "__main__" : 

    print("without monitoring : ", get_state(3, 7, False, 11))

    print("With monitoring : ", get_state(3, 7, True, 11)) 
