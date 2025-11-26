import fiftyone as fo
import fiftyone.zoo as foz

fo.config.dataset_zoo_dir = r"F:\SEMESTER 5\STAFF GUIDED PROJECT\COCO DATASET"

train_dataset = foz.load_zoo_dataset("coco-2017",split = "train",label_types = ["detections"],dataset_name = "Coco-2017 Training dataset")
validation_dataset = foz.load_zoo_dataset("coco-2017",split = "validation",label_types = ["detections"],dataset_name = "Coco-2017 Validation dataset")

print("Downloaded All files")