"""مولّد تلقائياً — مكتبة polyinfer لـ APL.

مكتبة polyinfer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية polyinfer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POLYINFER_FUNCS = {
    "بولينفير_إعداد_بينتشمارك_إعداد": "polyinfer.config.BenchmarkConfig",
    "بولينفير_إعداد_ينفيرينك_إعداد": "polyinfer.config.InferenceConfig",
    "بولينفير_باكيندس_أساس_باكيند": "polyinfer.backends.base.Backend",
    "بولينفير_باكيندس_أساس_باكيند_حمّل": "polyinfer.backends.base.Backend.load",
    "بولينفير_باكيندس_أساس_باكيند_سوبورتس_ديفيك": "polyinfer.backends.base.Backend.supports_device",
    "بولينفير_باكيندس_أساس_باكيند_هل_افيلابل": "polyinfer.backends.base.Backend.is_available",
    "بولينفير_باكيندس_أساس_كومبيليد_موديل": "polyinfer.backends.base.CompiledModel",
    "بولينفير_باكيندس_أساس_كومبيليد_موديل_بينتشمارك": "polyinfer.backends.base.CompiledModel.benchmark",
    "بولينفير_باكيندس_أساس_كومبيليد_موديل_شغّل": "polyinfer.backends.base.CompiledModel.run",
    "بولينفير_باكيندس_تينسورت_باكيند_تينسور_RT_باكيند": "polyinfer.backends.tensorrt.backend.TensorRTBackend",
    "بولينفير_باكيندس_تينسورت_باكيند_تينسور_RT_باكيند_حمّل": "polyinfer.backends.tensorrt.backend.TensorRTBackend.load",
    "بولينفير_باكيندس_تينسورت_باكيند_تينسور_RT_باكيند_هل_افيلابل": "polyinfer.backends.tensorrt.backend.TensorRTBackend.is_available",
    "بولينفير_باكيندس_تينسورت_باكيند_تينسور_RT_موديل": "polyinfer.backends.tensorrt.backend.TensorRTModel",
    "بولينفير_باكيندس_ريجيستري_باكيند_معلومات": "polyinfer.backends.registry.BackendInfo",
    "بولينفير_باكيندس_ريجيستري_باكيند_معلومات_جلب_ينستانك": "polyinfer.backends.registry.BackendInfo.get_instance",
    "بولينفير_باكيندس_ريجيستري_باكيند_معلومات_هل_افيلابل": "polyinfer.backends.registry.BackendInfo.is_available",
    "بولينفير_باكيندس_ريجيستري_جلب_باكيند": "polyinfer.backends.registry.get_backend",
    "بولينفير_باكيندس_ريجيستري_جلب_باكيندس_فور_ديفيك": "polyinfer.backends.registry.get_backends_for_device",
    "بولينفير_باكيندس_ريجيستري_جلب_بيست_باكيند": "polyinfer.backends.registry.get_best_backend",
    "بولينفير_باكيندس_ريجيستري_جلب_كل_باكيندس": "polyinfer.backends.registry.get_all_backends",
    "بولينفير_باكيندس_ريجيستري_ريجيستير_باكيند": "polyinfer.backends.registry.register_backend",
    "بولينفير_باكيندس_ريجيستري_قائمة_باكيندس": "polyinfer.backends.registry.list_backends",
    "بولينفير_باكيندس_وبينفينو_باكيند_افتح_VINO_باكيند": "polyinfer.backends.openvino.backend.OpenVINOBackend",
    "بولينفير_باكيندس_وبينفينو_باكيند_افتح_VINO_باكيند_جلب_افيلابل_ديفيسيس": "polyinfer.backends.openvino.backend.OpenVINOBackend.get_available_devices",
    "بولينفير_باكيندس_وبينفينو_باكيند_افتح_VINO_باكيند_حمّل": "polyinfer.backends.openvino.backend.OpenVINOBackend.load",
    "بولينفير_باكيندس_وبينفينو_باكيند_افتح_VINO_باكيند_هل_افيلابل": "polyinfer.backends.openvino.backend.OpenVINOBackend.is_available",
    "بولينفير_باكيندس_وبينفينو_باكيند_افتح_VINO_موديل": "polyinfer.backends.openvino.backend.OpenVINOModel",
    "بولينفير_باكيندس_وبينفينو_باكيند_افتح_VINO_موديل_شغّل": "polyinfer.backends.openvino.backend.OpenVINOModel.run",
    "بولينفير_باكيندس_ونكسرونتيم_باكيند_ONNX_رونتيم_باكيند": "polyinfer.backends.onnxruntime.backend.ONNXRuntimeBackend",
    "بولينفير_باكيندس_ونكسرونتيم_باكيند_ONNX_رونتيم_باكيند_جلب_افيلابل_بروفيديرس": "polyinfer.backends.onnxruntime.backend.ONNXRuntimeBackend.get_available_providers",
    "بولينفير_باكيندس_ونكسرونتيم_باكيند_ONNX_رونتيم_باكيند_حمّل": "polyinfer.backends.onnxruntime.backend.ONNXRuntimeBackend.load",
    "بولينفير_باكيندس_ونكسرونتيم_باكيند_ONNX_رونتيم_باكيند_هل_افيلابل": "polyinfer.backends.onnxruntime.backend.ONNXRuntimeBackend.is_available",
    "بولينفير_باكيندس_ونكسرونتيم_باكيند_ONNX_رونتيم_موديل": "polyinfer.backends.onnxruntime.backend.ONNXRuntimeModel",
    "بولينفير_باكيندس_ونكسرونتيم_باكيند_ONNX_رونتيم_موديل_شغّل": "polyinfer.backends.onnxruntime.backend.ONNXRuntimeModel.run",
    "بولينفير_باكيندس_يري_باكيند_IREE_باكيند": "polyinfer.backends.iree.backend.IREEBackend",
    "بولينفير_باكيندس_يري_باكيند_IREE_باكيند_حمّل": "polyinfer.backends.iree.backend.IREEBackend.load",
    "بولينفير_باكيندس_يري_باكيند_IREE_باكيند_حمّل_فمفب": "polyinfer.backends.iree.backend.IREEBackend.load_vmfb",
    "بولينفير_باكيندس_يري_باكيند_IREE_باكيند_ديتيكت_فولكان_ديفيسيس": "polyinfer.backends.iree.backend.IREEBackend.detect_vulkan_devices",
    "بولينفير_باكيندس_يري_باكيند_IREE_باكيند_قائمة_فولكان_تارجيتس": "polyinfer.backends.iree.backend.IREEBackend.list_vulkan_targets",
    "بولينفير_باكيندس_يري_باكيند_IREE_باكيند_كومبيل_ملير": "polyinfer.backends.iree.backend.IREEBackend.compile_mlir",
    "بولينفير_باكيندس_يري_باكيند_IREE_باكيند_هل_افيلابل": "polyinfer.backends.iree.backend.IREEBackend.is_available",
    "بولينفير_باكيندس_يري_باكيند_IREE_باكيند_يميت_ملير": "polyinfer.backends.iree.backend.IREEBackend.emit_mlir",
    "بولينفير_باكيندس_يري_باكيند_IREE_كومبيل_خيارات": "polyinfer.backends.iree.backend.IREECompileOptions",
    "بولينفير_باكيندس_يري_باكيند_IREE_كومبيل_خيارات_إلى_كومبيل_أعلام": "polyinfer.backends.iree.backend.IREECompileOptions.to_compile_flags",
    "بولينفير_باكيندس_يري_باكيند_IREE_كومبيل_خيارات_إلى_يمبورت_أعلام": "polyinfer.backends.iree.backend.IREECompileOptions.to_import_flags",
    "بولينفير_باكيندس_يري_باكيند_IREE_كومبيلاتيون_خطأ": "polyinfer.backends.iree.backend.IREECompilationError",
    "بولينفير_باكيندس_يري_باكيند_IREE_موديل": "polyinfer.backends.iree.backend.IREEModel",
    "بولينفير_باكيندس_يري_باكيند_MLIR_اوتبوت": "polyinfer.backends.iree.backend.MLIROutput",
    "بولينفير_باكيندس_يري_باكيند_MLIR_اوتبوت_ساف": "polyinfer.backends.iree.backend.MLIROutput.save",
    "بولينفير_باكيندس_يري_باكيند_فولكان_GPU_فيندور": "polyinfer.backends.iree.backend.VulkanGPUVendor",
    "بولينفير_باكيندس_يري_باكيند_فولكان_تارجيت": "polyinfer.backends.iree.backend.VulkanTarget",
    "بولينفير_ديسكوفيري_جلب_باكيند": "polyinfer.discovery.get_backend",
    "بولينفير_ديسكوفيري_جلب_ديفيك_باكيندس": "polyinfer.discovery.get_device_backends",
    "بولينفير_ديسكوفيري_ديفيك_معلومات": "polyinfer.discovery.DeviceInfo",
    "بولينفير_ديسكوفيري_سيستيم_معلومات": "polyinfer.discovery.system_info",
    "بولينفير_ديسكوفيري_سيليكت_باكيند": "polyinfer.discovery.select_backend",
    "بولينفير_ديسكوفيري_قائمة_باكيندس": "polyinfer.discovery.list_backends",
    "بولينفير_ديسكوفيري_قائمة_ديفيسيس": "polyinfer.discovery.list_devices",
    "بولينفير_ديسكوفيري_هل_افيلابل": "polyinfer.discovery.is_available",
    "بولينفير_كلي_كمد_بينتشمارك": "polyinfer.cli.cmd_benchmark",
    "بولينفير_كلي_كمد_شغّل": "polyinfer.cli.cmd_run",
    "بولينفير_كلي_كمد_معلومات": "polyinfer.cli.cmd_info",
    "بولينفير_كلي_مين": "polyinfer.cli.main",
    "بولينفير_كوانتيزاتيون_كاليبراتيون_ميثود": "polyinfer.quantization.CalibrationMethod",
    "بولينفير_كوانتيزاتيون_كوانتيز": "polyinfer.quantization.quantize",
    "بولينفير_كوانتيزاتيون_كوانتيز_ديناميك": "polyinfer.quantization.quantize_dynamic",
    "بولينفير_كوانتيزاتيون_كوانتيز_ستاتيك": "polyinfer.quantization.quantize_static",
    "بولينفير_كوانتيزاتيون_كوانتيز_فور_تينسورت": "polyinfer.quantization.quantize_for_tensorrt",
    "بولينفير_كوانتيزاتيون_كوانتيزاتيون_إعداد": "polyinfer.quantization.QuantizationConfig",
    "بولينفير_كوانتيزاتيون_كوانتيزاتيون_ميثود": "polyinfer.quantization.QuantizationMethod",
    "بولينفير_كوانتيزاتيون_كوانتيزاتيون_نتيجة": "polyinfer.quantization.QuantizationResult",
    "بولينفير_كوانتيزاتيون_كوانتيزاتيون_نوع": "polyinfer.quantization.QuantizationType",
    "بولينفير_كوانتيزاتيون_كونفيرت_إلى_فب_16": "polyinfer.quantization.convert_to_fp16",
    "بولينفير_ملير_كومبيل_ملير": "polyinfer.mlir.compile_mlir",
    "بولينفير_ملير_يكسبورت_ملير": "polyinfer.mlir.export_mlir",
    "بولينفير_موديل_حمّل": "polyinfer.model.load",
    "بولينفير_موديل_موديل": "polyinfer.model.Model",
    "بولينفير_موديل_موديل_بينتشمارك": "polyinfer.model.Model.benchmark",
    "بولينفير_موديل_موديل_شغّل": "polyinfer.model.Model.run",
    "بولينفير_نفيديا_سيتوب_جلب_نفيديا_معلومات": "polyinfer.nvidia_setup.get_nvidia_info",
    "بولينفير_نفيديا_سيتوب_سيتوب_تينسورت_باثس": "polyinfer.nvidia_setup.setup_tensorrt_paths",
    "بولينفير_نفيديا_سيتوب_سيتوب_نفيديا_ليبراريس": "polyinfer.nvidia_setup.setup_nvidia_libraries",
    "بولينفير_نفيديا_سيتوب_فيكس_ونكسرونتيم_كونفليكت": "polyinfer.nvidia_setup.fix_onnxruntime_conflict",
}

POLYINFER_CONSTS = {
    "بولينفير_باكيندس_تينسورت_باكيند_تينسورت_افيلابل": "polyinfer.backends.tensorrt.backend.TENSORRT_AVAILABLE",
    "بولينفير_باكيندس_وبينفينو_باكيند_وبينفينو_افيلابل": "polyinfer.backends.openvino.backend.OPENVINO_AVAILABLE",
    "بولينفير_باكيندس_ونكسرونتيم_باكيند_ونكسرونتيم_افيلابل": "polyinfer.backends.onnxruntime.backend.ONNXRUNTIME_AVAILABLE",
    "بولينفير_باكيندس_يري_باكيند_IREE_رونتيم_افيلابل": "polyinfer.backends.iree.backend.IREE_RUNTIME_AVAILABLE",
    "بولينفير_باكيندس_يري_باكيند_IREE_كومبيلير_افيلابل": "polyinfer.backends.iree.backend.IREE_COMPILER_AVAILABLE",
    "بولينفير_باكيندس_يري_باكيند_فولكان_GPU_فيندور_AMD": "polyinfer.backends.iree.backend.VulkanGPUVendor.AMD",
    "بولينفير_باكيندس_يري_باكيند_فولكان_GPU_فيندور_ARM": "polyinfer.backends.iree.backend.VulkanGPUVendor.ARM",
    "بولينفير_باكيندس_يري_باكيند_فولكان_GPU_فيندور_INTEL": "polyinfer.backends.iree.backend.VulkanGPUVendor.INTEL",
    "بولينفير_باكيندس_يري_باكيند_فولكان_GPU_فيندور_كوالكوم": "polyinfer.backends.iree.backend.VulkanGPUVendor.QUALCOMM",
    "بولينفير_باكيندس_يري_باكيند_فولكان_GPU_فيندور_نفيديا": "polyinfer.backends.iree.backend.VulkanGPUVendor.NVIDIA",
    "بولينفير_باكيندس_يري_باكيند_فولكان_GPU_فيندور_ونكنون": "polyinfer.backends.iree.backend.VulkanGPUVendor.UNKNOWN",
    "بولينفير_ملير_TYPE_تشيكينج": "polyinfer.mlir.TYPE_CHECKING",
}

IMPORT_MODULES = ['polyinfer', 'polyinfer.backends.base', 'polyinfer.backends.iree.backend', 'polyinfer.backends.onnxruntime.backend', 'polyinfer.backends.openvino.backend', 'polyinfer.backends.registry', 'polyinfer.backends.tensorrt.backend', 'polyinfer.cli', 'polyinfer.compare', 'polyinfer.config', 'polyinfer.discovery', 'polyinfer.mlir', 'polyinfer.model', 'polyinfer.nvidia_setup', 'polyinfer.quantization']
IMPORT_CHECK = r"(?<![\w.])(?:polyinfer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POLYINFER_HELP = [
    "# polyinfer - مكتبة polyinfer للغة APL",
]

_POLYINFER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _polyinfer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POLYINFER_CONSTS:
        return POLYINFER_CONSTS[word]
    if word in POLYINFER_FUNCS:
        return POLYINFER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POLYINFER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POLYINFER_TOKEN.sub(_polyinfer_replace, text)
