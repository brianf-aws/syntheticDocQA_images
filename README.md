---
dataset_info:
  features:
  - name: query
    dtype: string
  - name: image
    dtype: image
  - name: image_filename
    dtype: string
  - name: answer
    dtype: string
  - name: page
    dtype: string
  - name: model
    dtype: string
  - name: prompt
    dtype: string
  - name: source
    dtype: string
  splits:
  - name: test
    num_bytes: 349920708.0
    num_examples: 1000
  download_size: 304734000
  dataset_size: 349920708.0
configs:
- config_name: default
  data_files:
  - split: test
    path: data/test-*
---
