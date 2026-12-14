"""Tests for Kubernetes GPU label formatters."""
import pytest

from sky.provision.kubernetes import utils


@pytest.mark.parametrize('accelerator,label_value', [
    ('H100', 'nvidia-h100-80gb'),
    ('H100-MEGA-80GB', 'nvidia-h100-mega-80gb'),
    ('H200', 'nvidia-h200-141gb'),
    ('A100-80GB', 'nvidia-a100-80gb'),
    ('L4', 'nvidia-l4'),
    ('T4', 'nvidia-tesla-t4'),
])
def test_gke_label_value(accelerator, label_value):
    formatter = utils.GKELabelFormatter
    assert formatter.get_label_value(accelerator) == label_value


@pytest.mark.parametrize('label_value,accelerator', [
    ('nvidia-h100-80gb', 'H100'),
    ('nvidia-h100-mega-80gb', 'H100-MEGA-80GB'),
    ('nvidia-h200-141gb', 'H200'),
    ('nvidia-a100-80gb', 'A100-80GB'),
    ('nvidia-l4', 'L4'),
    ('nvidia-tesla-t4', 'T4'),
])
def test_gke_accelerator_from_label_value(label_value, accelerator):
    formatter = utils.GKELabelFormatter
    assert formatter.get_accelerator_from_label_value(
        label_value) == accelerator


def test_gke_h200_round_trip():
    formatter = utils.GKELabelFormatter
    label_value = formatter.get_label_value('H200')
    assert formatter.get_accelerator_from_label_value(label_value) == 'H200'
