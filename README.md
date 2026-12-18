# DART-AIR-DEFENCE-SYSTEMS-SOFTWARE

PyQt5 desktop fire-control software for the **DART (Dumlupınar Ar-Ge Takımı)** Air Defense Systems project. It combines **YOLOv8** object detection, **SORT** multi-object tracking, per-target **Kalman filtering**, target priority scoring, multi-stage mission logic, and **ROS 1** turret actuation commands.

---

## System Architecture

```mermaid
flowchart LR
    CAM["Camera (OpenCV)"] --> UI["PyQt5 FireControl GUI (view/fire_control.py)"]
    UI --> STG["StageFactory (Stage0 / Stage1 / Stage2 / Stage3)"]
    STG --> DET["TargetDetection (YOLOv8 + SORT + KalmanFilter)"]
    DET --> SCORE["TargetScoringSystem (Size & Distance Priority)"]
    STG --> PUB["ROS 1 Publisher (util/comm_class.py)"]
    PUB -->|"x_pos_topic, y_pos_topic, shot_topic (Int32)"| TUR["Turret Controller / Arduino ROS Bridge"]
```

---

## Repository Structure

| Path | Responsibility |
| :--- | :--- |
| `view/main.py` | Application entry point launching the PyQt5 `FireControl` main window. |
| `view/fire_control.py` | Main fire-control GUI (`ui/fire_control.ui`) with live mirrored camera display, manual/autonomous mode switching, stage selection popup, target-search toggle, fire button, and live event log box. |
| `view/select_stage.py` | Dialog window (`ui/select_stage.ui`) emitting the selected autonomous stage (`stage1`–`stage3`). |
| `image_processing/target_detection.py` | YOLOv8 (`best_angajman.pt` / `yolov8n.pt`) detection combined with SORT multi-object tracking (`util/sort.py`) and per-track-ID `KalmanFilter` current/future position prediction. |
| `image_processing/main_controller.py` | Controller bridge holding the active `TargetDetection` instance. |
| `stages/base_stage.py` & `stages/stage_factory.py` | Abstract stage interface and factory creating `Stage0` (manual), `Stage1`, `Stage2` (autonomous center-aligned firing), and `Stage3` (engagement mode voting for `A`/`B` rotation and target balloon with operator confirmation dialog). |
| `mod_system/` | Singleton mode manager (`Mode`, `ModeTypes.MANUAL`, `ModeTypes.AUTONOMOUS`). |
| `model/balloon.py` | Tracked balloon entity encapsulating bounding box, track ID, Kalman predictions, label, and score. |
| `util/comm_class.py` | ROS 1 `Publisher` node (`sender_node_pos`) publishing `std_msgs/Int32` commands to `x_pos_topic`, `y_pos_topic`, and `shot_topic` (including engagement rotation angles `45` / `315`). |
| `util/target_scoring_system.py` & `util/calculation_size_distance.py` | Target size classification (`small`/`medium`/`large`) and proximity-weighted priority scoring. |
| `util/kalman_filter.py` & `util/sort.py` | State estimation and SORT tracking algorithms. |
| `util/camera.py`, `util/system.py`, `util/find_target.py`, `util/logger.py` | Hardware camera wrapper, system/search state managers, and PyQt log-box logger. |
| `ui/` & `media/` | Qt Designer `.ui` layouts and DART logo asset. |
| `yolov8n.pt` | Pretrained YOLOv8 nano weights included for baseline testing. |

---

## Mission Stages

- **Manual (`Stage0`):** Default startup mode with direct operator control.
- **Stage 1 (`Stage1`):** Autonomous detection and tracking workflow.
- **Stage 2 (`Stage2`):** Autonomous target engagement that checks target alignment within `±30 px` of frame center (`center_empty`) and publishes fire/position ROS commands.
- **Stage 3 (`Stage3`):** Engagement recognition mode that samples detected labels over 10+ frames, computes statistical modes for direction (`A` / `B`) and target balloon type, prompts the operator via an `ANGAJMAN ONAYI` dialog, rotates toward the confirmed sector (`45` or `315`), and executes firing commands.

---

## Requirements

- **Ubuntu / ROS 1** (`rospy`, `std_msgs`)
- **Python 3.8+** packages:
  - `PyQt5`
  - `opencv-python`
  - `ultralytics` (YOLOv8)
  - `numpy`
  - `filterpy` / `scipy` (for `util/sort.py`)
- Custom trained YOLOv8 weights (`best_angajman.pt`) for Stage 3 engagement labels, or update `model_path` in `image_processing/target_detection.py` to use `yolov8n.pt`.

---

## Running

1. Start ROS Master (`roscore`) and your turret serial/ROS bridge.
2. Launch the fire-control GUI from the repository root:
   ```bash
   python3 -m view.main
   ```

> For the refactored Dependency-Injection architecture with TFmini LiDAR, QR detection, restricted zones, and Arduino CAN Bus firmware, see [`dart_air_defense_systems_fire_control_interface-main-dev`](https://github.com/pieceofconfu/dart_air_defense_systems_fire_control_interface-main-dev).
