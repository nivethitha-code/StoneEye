import os
import shutil

train_images_dir = "F:/SEMESTER 5/STAFF GUIDED PROJECT/KIDNEY STONE DATASET/KINDNEY STONE DETECTION/train/images"
train_labels_dir = "F:/SEMESTER 5/STAFF GUIDED PROJECT/KIDNEY STONE DATASET/KINDNEY STONE DETECTION/train/labels"
train_stone_dir = "F:/SEMESTER 5/STAFF GUIDED PROJECT/KIDNEY STONE DATASET/KINDNEY STONE DETECTION/train/classification/stone"
train_no_stone_dir = "F:/SEMESTER 5/STAFF GUIDED PROJECT/KIDNEY STONE DATASET/KINDNEY STONE DETECTION/train/classification/no_stone"


for img_file in os.listdir(train_images_dir):

    # corresponding label file
    label_file = os.path.splitext(img_file)[0] + ".txt"
    label_path = os.path.join(train_labels_dir, label_file)

    # check if label exists and has content
    if os.path.exists(label_path) and os.path.getsize(label_path) > 0:
        # image has stone
        shutil.copy(os.path.join(train_images_dir, img_file), os.path.join(train_stone_dir, img_file))
    else:
        # no stone
        shutil.copy(os.path.join(train_images_dir, img_file), os.path.join(train_no_stone_dir, img_file))


valid_images_dir = "F:/SEMESTER 5/STAFF GUIDED PROJECT/KIDNEY STONE DATASET/KINDNEY STONE DETECTION/valid/images"
valid_labels_dir = "F:/SEMESTER 5/STAFF GUIDED PROJECT/KIDNEY STONE DATASET/KINDNEY STONE DETECTION/valid/labels"
valid_stone_dir = "F:/SEMESTER 5/STAFF GUIDED PROJECT/KIDNEY STONE DATASET/KINDNEY STONE DETECTION/valid/classification/stone"
valid_no_stone_dir = "F:/SEMESTER 5/STAFF GUIDED PROJECT/KIDNEY STONE DATASET/KINDNEY STONE DETECTION/valid/classification/no_stone"

for img_file in os.listdir(valid_images_dir):

    # corresponding label file
    label_file = os.path.splitext(img_file)[0] + ".txt"
    label_path = os.path.join(valid_labels_dir, label_file)

    # check if label exists and has content
    if os.path.exists(label_path) and os.path.getsize(label_path) > 0:
        # image has stone
        shutil.copy(os.path.join(valid_images_dir, img_file), os.path.join(valid_stone_dir, img_file))
    else:
        # no stone
        shutil.copy(os.path.join(valid_images_dir, img_file), os.path.join(valid_no_stone_dir, img_file))


test_images_dir = "F:/SEMESTER 5/STAFF GUIDED PROJECT/KIDNEY STONE DATASET/KINDNEY STONE DETECTION/test/images"
test_labels_dir = "F:/SEMESTER 5/STAFF GUIDED PROJECT/KIDNEY STONE DATASET/KINDNEY STONE DETECTION/test/labels"
test_stone_dir = "F:/SEMESTER 5/STAFF GUIDED PROJECT/KIDNEY STONE DATASET/KINDNEY STONE DETECTION/test/classification/stone"
test_no_stone_dir = "F:/SEMESTER 5/STAFF GUIDED PROJECT/KIDNEY STONE DATASET/KINDNEY STONE DETECTION/test/classification/no_stone"

for img_file in os.listdir(test_images_dir):

    # corresponding label file
    label_file = os.path.splitext(img_file)[0] + ".txt"
    label_path = os.path.join(test_labels_dir, label_file)

    # check if label exists and has content
    if os.path.exists(label_path) and os.path.getsize(label_path) > 0:
        # image has stone
        shutil.copy(os.path.join(test_images_dir, img_file), os.path.join(test_stone_dir, img_file))
    else:
        # no stone
        shutil.copy(os.path.join(test_images_dir, img_file), os.path.join(test_no_stone_dir, img_file))