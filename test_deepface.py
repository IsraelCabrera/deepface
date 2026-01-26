from deepface import DeepFace
DeepFace.analyze(img_path="/media/images/ai/z-image_00284_.png", actions=["age","gender","emotion","race"], detector_backend="opencv", enforce_detection=False)
