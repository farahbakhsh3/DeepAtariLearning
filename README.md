# DeepAtariLearning

A small, experimental imitation-learning project that learns to predict Atari joystick actions from screenshots recorded while a human plays.

The project is split into two parts:

- **Data capture (Visual Basic 6):** `prjKeyScreen` records screenshots and the associated keyboard/action information.
- **Model training and playback (Python):** the Python scripts preprocess the captured images, train a convolutional neural network, and use the trained model to control an Atari environment.

The goal is to imitate a recorded player's behavior. This is **behavior cloning**, not reinforcement learning: the model learns from the examples supplied to it and is not trained to discover an optimal policy through rewards.

## Project status

This is a research/learning project with an older software stack. The `Conv2D` pipeline is the primary documented path. The `ConvLSTM2D` option is experimental and should not be assumed to learn meaningful temporal behavior yet.

The current preprocessing code gives each ConvLSTM sample a sequence length of one frame. Consequently, the model does not receive a multi-frame history from which to learn motion over time. The training code also uses a sigmoid output with categorical cross-entropy; this setup deserves review before treating model scores as reliable multi-class action-prediction metrics.

## Repository layout

| Path | Purpose |
| --- | --- |
| `atari2600/` | Stella Atari emulator and the game ROM files included in the repository. |
| `prjKeyScreen/` | Visual Basic 6 screenshot/data-capture application. Captured data is expected under `prjKeyScreen/Data/`. |
| `prepare.py` | Selects a game/model, loads captured images, resizes and converts them to grayscale, and writes NumPy datasets. |
| `train.py` | Defines the Conv2D and ConvLSTM2D models, trains the selected model, and saves its weights. |
| `play.py` | Loads trained weights and runs the model in a Gym Atari environment. |
| `action_keys.py` | Maps recorded action identifiers to the action classes used by the models. |
| `new.ipynb` | An exploratory Jupyter notebook. |

## Workflow

### 1. Capture demonstrations

On Windows:

1. Start the Stella emulator from `atari2600/`.
2. Start the `prjKeyScreen` application.
3. Play the selected game while the capture application records screenshots and action labels.
4. Check that the captured files are present in `prjKeyScreen/Data/` before continuing.

The number and quality of demonstrations matter. The model can only imitate patterns represented in the collected data. Include varied game situations and actions rather than recording only a narrow part of a game.

### 2. Prepare the dataset

Run:

```bash
python prepare.py
```

The script asks you to select one of six games:

1. Boxing
2. RiverRaid
3. Enduro
4. SeaQuest
5. Tennis
6. SpaceInvaders

It then asks you to select `Conv2D` or `ConvLSTM2D`.

The preprocessing code reads images from `./prjKeyScreen/Data/`, resizes them to **105 × 80** pixels, converts them to grayscale, and creates:

- `X.npy`: processed image data.
- `Y.npy`: action labels.

Keep a backup of the captured images. Do not delete the original data until you have checked that both NumPy files were created successfully and contain the expected number of samples.

### 3. Train the model

Run:

```bash
python train.py
```

The script loads `X.npy` and `Y.npy`, asks for the game/model selection again, and offers two choices:

- `z`: train from randomly initialized weights.
- `r`: load the existing weights and continue training.

The current training defaults are **100 epochs**, a **batch size of 50**, and a **5% validation split**. The resulting weights are saved using a name based on the selected model and game, for example `Conv2D_Boxing.h5`.

Use the same game and model selections in preparation, training, and playback. The scripts do not currently provide a shared configuration file to enforce this automatically.

### 4. Run the trained model

Run:

```bash
python play.py
```

Select the same game and model used during training. The script loads the corresponding weights, creates a Gym environment, and runs five episodes while displaying the predicted action and episode reward.

## Game and model compatibility

The game selection determines the environment name and output action count in `prepare.py`. The current mappings are:

| Game | Gym environment | Output classes |
| --- | --- | ---: |
| Boxing | `Boxing-v0` | 18 |
| RiverRaid | `Riverraid-v0` | 18 |
| Enduro | `Enduro-v0` | 9 |
| SeaQuest | `Seaquest-v0` | 18 |
| Tennis | `Tennis-v0` | 18 |
| SpaceInvaders | `SpaceInvaders-v0` | 6 |

These are legacy Gym Atari environment identifiers. They may not be available in a current Gym/Gymnasium installation without a compatible Atari package and ROM setup. The project uses the older Gym API (`reset()` returning an observation and `step()` returning four values); newer versions commonly use a different API. A compatible legacy environment may therefore be required, or the environment interaction code must be updated.

## Software and platform notes

- The capture application is a **Windows / Visual Basic 6** application.
- The Python scripts use NumPy, tqdm, scikit-image, Gym, and Keras. A compatible TensorFlow/Keras installation is also needed for the neural-network layers.
- No pinned dependency manifest is currently provided. The exact compatible versions have not been established in this repository; do not assume that installing the newest versions will work with this older code.
- The emulator and ROM distribution may be subject to separate licensing requirements. Check the relevant rights before redistributing ROM files.

Because the repository does not currently pin dependencies or provide an automated setup/test suite, first reproduce the workflow in an isolated Python environment and record the versions that work.

## Known limitations and improvement areas

- **ConvLSTM temporal input:** preprocessing currently wraps each individual frame in a sequence dimension of length one. A true temporal model needs ordered sequences of multiple consecutive frames and aligned action labels.
- **Output/loss configuration:** the final layer currently uses sigmoid activation while training uses categorical cross-entropy. For mutually exclusive action classes, a softmax output is generally the more conventional configuration. Any change should be evaluated against a reproducible baseline.
- **Legacy Atari API:** the Gym environment IDs and four-value `step()` interface are from an older API generation.
- **Data validation:** preprocessing assumes the expected directory and file naming structure exists. Validate the capture data before starting a long training run.
- **Action mapping:** the action-label conversion logic is game-specific. Verify that recorded labels map to the intended environment actions before comparing model accuracy or rewards.

## Scope

This repository is intended as an educational experiment in image preprocessing, supervised learning, and game-playing behavior imitation. It is not presented as a competitive Atari agent or as a modern reinforcement-learning implementation.
