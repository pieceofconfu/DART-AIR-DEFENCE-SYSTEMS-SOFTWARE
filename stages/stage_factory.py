from stages.stage0 import Stage0
from stages.stage1 import Stage1
from stages.stage2 import Stage2
from stages.stage3 import Stage3

class StageFactory:
    stage_classes = {
        "stage0": Stage0,
        "stage1": Stage1,
        "stage2": Stage2,
        "stage3": Stage3
    }

    @staticmethod
    def create_stage(stage_name):
        stage_class = StageFactory.stage_classes.get(stage_name)
        if stage_class:
            return stage_class()
        raise ValueError("Invalid stage name")