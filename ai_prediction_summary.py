def check_prediction(confidence, threshold=0.7):
    # TODO: return "Accepted" if confidence >= threshold, otherwise "Rejected"
    if confidence >= threshold:
        return "Accepted"
    else:
        return "Rejected"

# TODO: call check_prediction with two different confidence scores and print each result
print (check_prediction(0.8))  # Should print "Accepted"
print (check_prediction(0.6))  # Should print "Rejected"