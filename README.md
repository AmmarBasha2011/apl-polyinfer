# مكتبة polyinfer للغة APL

مكتبة polyinfer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `polyinfer`.

## التثبيت

```
عمار مكتبة تحميل polyinfer
```

أو من داخل مشروعك:

```apl
استورد polyinfer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `polyinfer`، فلازم تكون متسطبة:

```
pip install polyinfer
```

## الكلمات اللي بتضيفها

**95 عنصراً عربياً** (الدوال: 83، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بولينفير_إعداد_بينتشمارك_إعداد` | `polyinfer.config.BenchmarkConfig` | دالة |
| `بولينفير_إعداد_ينفيرينك_إعداد` | `polyinfer.config.InferenceConfig` | دالة |
| `بولينفير_باكيندس_أساس_باكيند` | `polyinfer.backends.base.Backend` | دالة |
| `بولينفير_باكيندس_أساس_باكيند_حمّل` | `polyinfer.backends.base.Backend.load` | دالة |
| `بولينفير_باكيندس_أساس_باكيند_سوبورتس_ديفيك` | `polyinfer.backends.base.Backend.supports_device` | دالة |
| `بولينفير_باكيندس_أساس_باكيند_هل_افيلابل` | `polyinfer.backends.base.Backend.is_available` | دالة |
| `بولينفير_باكيندس_أساس_كومبيليد_موديل` | `polyinfer.backends.base.CompiledModel` | دالة |
| `بولينفير_باكيندس_أساس_كومبيليد_موديل_بينتشمارك` | `polyinfer.backends.base.CompiledModel.benchmark` | دالة |
| `بولينفير_باكيندس_أساس_كومبيليد_موديل_شغّل` | `polyinfer.backends.base.CompiledModel.run` | دالة |
| `بولينفير_باكيندس_تينسورت_باكيند_تينسور_RT_باكيند` | `polyinfer.backends.tensorrt.backend.TensorRTBackend` | دالة |
| `بولينفير_باكيندس_تينسورت_باكيند_تينسور_RT_باكيند_حمّل` | `polyinfer.backends.tensorrt.backend.TensorRTBackend.load` | دالة |
| `بولينفير_باكيندس_تينسورت_باكيند_تينسور_RT_باكيند_هل_افيلابل` | `polyinfer.backends.tensorrt.backend.TensorRTBackend.is_available` | دالة |
| `بولينفير_باكيندس_تينسورت_باكيند_تينسور_RT_موديل` | `polyinfer.backends.tensorrt.backend.TensorRTModel` | دالة |
| `بولينفير_باكيندس_ريجيستري_باكيند_معلومات` | `polyinfer.backends.registry.BackendInfo` | دالة |
| `بولينفير_باكيندس_ريجيستري_باكيند_معلومات_جلب_ينستانك` | `polyinfer.backends.registry.BackendInfo.get_instance` | دالة |
| `بولينفير_باكيندس_ريجيستري_باكيند_معلومات_هل_افيلابل` | `polyinfer.backends.registry.BackendInfo.is_available` | دالة |
| `بولينفير_باكيندس_ريجيستري_جلب_باكيند` | `polyinfer.backends.registry.get_backend` | دالة |
| `بولينفير_باكيندس_ريجيستري_جلب_باكيندس_فور_ديفيك` | `polyinfer.backends.registry.get_backends_for_device` | دالة |
| `بولينفير_باكيندس_ريجيستري_جلب_بيست_باكيند` | `polyinfer.backends.registry.get_best_backend` | دالة |
| `بولينفير_باكيندس_ريجيستري_جلب_كل_باكيندس` | `polyinfer.backends.registry.get_all_backends` | دالة |
| `بولينفير_باكيندس_ريجيستري_ريجيستير_باكيند` | `polyinfer.backends.registry.register_backend` | دالة |
| `بولينفير_باكيندس_ريجيستري_قائمة_باكيندس` | `polyinfer.backends.registry.list_backends` | دالة |
| `بولينفير_باكيندس_وبينفينو_باكيند_افتح_VINO_باكيند` | `polyinfer.backends.openvino.backend.OpenVINOBackend` | دالة |
| `بولينفير_باكيندس_وبينفينو_باكيند_افتح_VINO_باكيند_جلب_افيلابل_ديفيسيس` | `polyinfer.backends.openvino.backend.OpenVINOBackend.get_available_devices` | دالة |
| `بولينفير_باكيندس_وبينفينو_باكيند_افتح_VINO_باكيند_حمّل` | `polyinfer.backends.openvino.backend.OpenVINOBackend.load` | دالة |
| `بولينفير_باكيندس_وبينفينو_باكيند_افتح_VINO_باكيند_هل_افيلابل` | `polyinfer.backends.openvino.backend.OpenVINOBackend.is_available` | دالة |
| `بولينفير_باكيندس_وبينفينو_باكيند_افتح_VINO_موديل` | `polyinfer.backends.openvino.backend.OpenVINOModel` | دالة |
| `بولينفير_باكيندس_وبينفينو_باكيند_افتح_VINO_موديل_شغّل` | `polyinfer.backends.openvino.backend.OpenVINOModel.run` | دالة |
| `بولينفير_باكيندس_ونكسرونتيم_باكيند_ONNX_رونتيم_باكيند` | `polyinfer.backends.onnxruntime.backend.ONNXRuntimeBackend` | دالة |
| `بولينفير_باكيندس_ونكسرونتيم_باكيند_ONNX_رونتيم_باكيند_جلب_افيلابل_بروفيديرس` | `polyinfer.backends.onnxruntime.backend.ONNXRuntimeBackend.get_available_providers` | دالة |
| `بولينفير_باكيندس_ونكسرونتيم_باكيند_ONNX_رونتيم_باكيند_حمّل` | `polyinfer.backends.onnxruntime.backend.ONNXRuntimeBackend.load` | دالة |
| `بولينفير_باكيندس_ونكسرونتيم_باكيند_ONNX_رونتيم_باكيند_هل_افيلابل` | `polyinfer.backends.onnxruntime.backend.ONNXRuntimeBackend.is_available` | دالة |
| `بولينفير_باكيندس_ونكسرونتيم_باكيند_ONNX_رونتيم_موديل` | `polyinfer.backends.onnxruntime.backend.ONNXRuntimeModel` | دالة |
| `بولينفير_باكيندس_ونكسرونتيم_باكيند_ONNX_رونتيم_موديل_شغّل` | `polyinfer.backends.onnxruntime.backend.ONNXRuntimeModel.run` | دالة |
| `بولينفير_باكيندس_يري_باكيند_IREE_باكيند` | `polyinfer.backends.iree.backend.IREEBackend` | دالة |
| `بولينفير_باكيندس_يري_باكيند_IREE_باكيند_حمّل` | `polyinfer.backends.iree.backend.IREEBackend.load` | دالة |
| `بولينفير_باكيندس_يري_باكيند_IREE_باكيند_حمّل_فمفب` | `polyinfer.backends.iree.backend.IREEBackend.load_vmfb` | دالة |
| `بولينفير_باكيندس_يري_باكيند_IREE_باكيند_ديتيكت_فولكان_ديفيسيس` | `polyinfer.backends.iree.backend.IREEBackend.detect_vulkan_devices` | دالة |
| `بولينفير_باكيندس_يري_باكيند_IREE_باكيند_قائمة_فولكان_تارجيتس` | `polyinfer.backends.iree.backend.IREEBackend.list_vulkan_targets` | دالة |
| `بولينفير_باكيندس_يري_باكيند_IREE_باكيند_كومبيل_ملير` | `polyinfer.backends.iree.backend.IREEBackend.compile_mlir` | دالة |
| `بولينفير_باكيندس_يري_باكيند_IREE_باكيند_هل_افيلابل` | `polyinfer.backends.iree.backend.IREEBackend.is_available` | دالة |
| `بولينفير_باكيندس_يري_باكيند_IREE_باكيند_يميت_ملير` | `polyinfer.backends.iree.backend.IREEBackend.emit_mlir` | دالة |
| `بولينفير_باكيندس_يري_باكيند_IREE_كومبيل_خيارات` | `polyinfer.backends.iree.backend.IREECompileOptions` | دالة |
| `بولينفير_باكيندس_يري_باكيند_IREE_كومبيل_خيارات_إلى_كومبيل_أعلام` | `polyinfer.backends.iree.backend.IREECompileOptions.to_compile_flags` | دالة |
| `بولينفير_باكيندس_يري_باكيند_IREE_كومبيل_خيارات_إلى_يمبورت_أعلام` | `polyinfer.backends.iree.backend.IREECompileOptions.to_import_flags` | دالة |
| `بولينفير_باكيندس_يري_باكيند_IREE_كومبيلاتيون_خطأ` | `polyinfer.backends.iree.backend.IREECompilationError` | دالة |
| `بولينفير_باكيندس_يري_باكيند_IREE_موديل` | `polyinfer.backends.iree.backend.IREEModel` | دالة |
| `بولينفير_باكيندس_يري_باكيند_MLIR_اوتبوت` | `polyinfer.backends.iree.backend.MLIROutput` | دالة |
| `بولينفير_باكيندس_يري_باكيند_MLIR_اوتبوت_ساف` | `polyinfer.backends.iree.backend.MLIROutput.save` | دالة |
| `بولينفير_باكيندس_يري_باكيند_فولكان_GPU_فيندور` | `polyinfer.backends.iree.backend.VulkanGPUVendor` | دالة |
| `بولينفير_باكيندس_يري_باكيند_فولكان_تارجيت` | `polyinfer.backends.iree.backend.VulkanTarget` | دالة |
| `بولينفير_ديسكوفيري_جلب_باكيند` | `polyinfer.discovery.get_backend` | دالة |
| `بولينفير_ديسكوفيري_جلب_ديفيك_باكيندس` | `polyinfer.discovery.get_device_backends` | دالة |
| `بولينفير_ديسكوفيري_ديفيك_معلومات` | `polyinfer.discovery.DeviceInfo` | دالة |
| `بولينفير_ديسكوفيري_سيستيم_معلومات` | `polyinfer.discovery.system_info` | دالة |
| `بولينفير_ديسكوفيري_سيليكت_باكيند` | `polyinfer.discovery.select_backend` | دالة |
| `بولينفير_ديسكوفيري_قائمة_باكيندس` | `polyinfer.discovery.list_backends` | دالة |
| `بولينفير_ديسكوفيري_قائمة_ديفيسيس` | `polyinfer.discovery.list_devices` | دالة |
| `بولينفير_ديسكوفيري_هل_افيلابل` | `polyinfer.discovery.is_available` | دالة |
| `بولينفير_كلي_كمد_بينتشمارك` | `polyinfer.cli.cmd_benchmark` | دالة |
| `بولينفير_كلي_كمد_شغّل` | `polyinfer.cli.cmd_run` | دالة |
| `بولينفير_كلي_كمد_معلومات` | `polyinfer.cli.cmd_info` | دالة |
| `بولينفير_كلي_مين` | `polyinfer.cli.main` | دالة |
| `بولينفير_كوانتيزاتيون_كاليبراتيون_ميثود` | `polyinfer.quantization.CalibrationMethod` | دالة |
| `بولينفير_كوانتيزاتيون_كوانتيز` | `polyinfer.quantization.quantize` | دالة |
| `بولينفير_كوانتيزاتيون_كوانتيز_ديناميك` | `polyinfer.quantization.quantize_dynamic` | دالة |
| `بولينفير_كوانتيزاتيون_كوانتيز_ستاتيك` | `polyinfer.quantization.quantize_static` | دالة |
| `بولينفير_كوانتيزاتيون_كوانتيز_فور_تينسورت` | `polyinfer.quantization.quantize_for_tensorrt` | دالة |
| `بولينفير_كوانتيزاتيون_كوانتيزاتيون_إعداد` | `polyinfer.quantization.QuantizationConfig` | دالة |
| `بولينفير_كوانتيزاتيون_كوانتيزاتيون_ميثود` | `polyinfer.quantization.QuantizationMethod` | دالة |
| `بولينفير_كوانتيزاتيون_كوانتيزاتيون_نتيجة` | `polyinfer.quantization.QuantizationResult` | دالة |
| `بولينفير_كوانتيزاتيون_كوانتيزاتيون_نوع` | `polyinfer.quantization.QuantizationType` | دالة |
| `بولينفير_كوانتيزاتيون_كونفيرت_إلى_فب_16` | `polyinfer.quantization.convert_to_fp16` | دالة |
| `بولينفير_ملير_كومبيل_ملير` | `polyinfer.mlir.compile_mlir` | دالة |
| `بولينفير_ملير_يكسبورت_ملير` | `polyinfer.mlir.export_mlir` | دالة |
| `بولينفير_موديل_حمّل` | `polyinfer.model.load` | دالة |
| `بولينفير_موديل_موديل` | `polyinfer.model.Model` | دالة |
| `بولينفير_موديل_موديل_بينتشمارك` | `polyinfer.model.Model.benchmark` | دالة |
| `بولينفير_موديل_موديل_شغّل` | `polyinfer.model.Model.run` | دالة |
| `بولينفير_نفيديا_سيتوب_جلب_نفيديا_معلومات` | `polyinfer.nvidia_setup.get_nvidia_info` | دالة |
| `بولينفير_نفيديا_سيتوب_سيتوب_تينسورت_باثس` | `polyinfer.nvidia_setup.setup_tensorrt_paths` | دالة |
| `بولينفير_نفيديا_سيتوب_سيتوب_نفيديا_ليبراريس` | `polyinfer.nvidia_setup.setup_nvidia_libraries` | دالة |
| `بولينفير_نفيديا_سيتوب_فيكس_ونكسرونتيم_كونفليكت` | `polyinfer.nvidia_setup.fix_onnxruntime_conflict` | دالة |
| `بولينفير_باكيندس_تينسورت_باكيند_تينسورت_افيلابل` | `polyinfer.backends.tensorrt.backend.TENSORRT_AVAILABLE` | ثابت |
| `بولينفير_باكيندس_وبينفينو_باكيند_وبينفينو_افيلابل` | `polyinfer.backends.openvino.backend.OPENVINO_AVAILABLE` | ثابت |
| `بولينفير_باكيندس_ونكسرونتيم_باكيند_ونكسرونتيم_افيلابل` | `polyinfer.backends.onnxruntime.backend.ONNXRUNTIME_AVAILABLE` | ثابت |
| `بولينفير_باكيندس_يري_باكيند_IREE_رونتيم_افيلابل` | `polyinfer.backends.iree.backend.IREE_RUNTIME_AVAILABLE` | ثابت |
| `بولينفير_باكيندس_يري_باكيند_IREE_كومبيلير_افيلابل` | `polyinfer.backends.iree.backend.IREE_COMPILER_AVAILABLE` | ثابت |
| `بولينفير_باكيندس_يري_باكيند_فولكان_GPU_فيندور_AMD` | `polyinfer.backends.iree.backend.VulkanGPUVendor.AMD` | ثابت |
| `بولينفير_باكيندس_يري_باكيند_فولكان_GPU_فيندور_ARM` | `polyinfer.backends.iree.backend.VulkanGPUVendor.ARM` | ثابت |
| `بولينفير_باكيندس_يري_باكيند_فولكان_GPU_فيندور_INTEL` | `polyinfer.backends.iree.backend.VulkanGPUVendor.INTEL` | ثابت |
| `بولينفير_باكيندس_يري_باكيند_فولكان_GPU_فيندور_كوالكوم` | `polyinfer.backends.iree.backend.VulkanGPUVendor.QUALCOMM` | ثابت |
| `بولينفير_باكيندس_يري_باكيند_فولكان_GPU_فيندور_نفيديا` | `polyinfer.backends.iree.backend.VulkanGPUVendor.NVIDIA` | ثابت |
| `بولينفير_باكيندس_يري_باكيند_فولكان_GPU_فيندور_ونكنون` | `polyinfer.backends.iree.backend.VulkanGPUVendor.UNKNOWN` | ثابت |
| `بولينفير_ملير_TYPE_تشيكينج` | `polyinfer.mlir.TYPE_CHECKING` | ثابت |
