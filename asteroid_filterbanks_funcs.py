"""مولّد تلقائياً — مكتبة asteroid_filterbanks لـ APL.

مكتبة asteroid_filterbanks للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asteroid_filterbanks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASTEROID_FILTERBANKS_FUNCS = {
    "استيرويد_فيلتيربانكس_اناليتيك_فري_فب_اناليتيك_فري_FB": "asteroid_filterbanks.analytic_free_fb.AnalyticFreeFB",
    "استيرويد_فيلتيربانكس_اناليتيك_فري_فب_اناليتيك_فري_FB_فيلتيرس": "asteroid_filterbanks.analytic_free_fb.AnalyticFreeFB.filters",
    "استيرويد_فيلتيربانكس_اناليتيك_فري_فب_رفت": "asteroid_filterbanks.analytic_free_fb.rfft",
    "استيرويد_فيلتيربانكس_اناليتيك_فري_فب_كونج": "asteroid_filterbanks.analytic_free_fb.conj",
    "استيرويد_فيلتيربانكس_اناليتيك_فري_فب_يرفت": "asteroid_filterbanks.analytic_free_fb.irfft",
    "استيرويد_فيلتيربانكس_بارام_سينك_فب_بارام_سينك_FB": "asteroid_filterbanks.param_sinc_fb.ParamSincFB",
    "استيرويد_فيلتيربانكس_بارام_سينك_فب_بارام_سينك_FB_إلى_ميل": "asteroid_filterbanks.param_sinc_fb.ParamSincFB.to_mel",
    "استيرويد_فيلتيربانكس_بارام_سينك_فب_بارام_سينك_FB_إلى_هز": "asteroid_filterbanks.param_sinc_fb.ParamSincFB.to_hz",
    "استيرويد_فيلتيربانكس_بارام_سينك_فب_بارام_سينك_FB_جلب_إعداد": "asteroid_filterbanks.param_sinc_fb.ParamSincFB.get_config",
    "استيرويد_فيلتيربانكس_بارام_سينك_فب_بارام_سينك_FB_فيلتيرس": "asteroid_filterbanks.param_sinc_fb.ParamSincFB.filters",
    "استيرويد_فيلتيربانكس_بارام_سينك_فب_بارام_سينك_FB_ماك_فيلتيرس": "asteroid_filterbanks.param_sinc_fb.ParamSincFB.make_filters",
    "استيرويد_فيلتيربانكس_بسين_PCEN": "asteroid_filterbanks.pcen.PCEN",
    "استيرويد_فيلتيربانكس_بسين_PCEN_فوروارد": "asteroid_filterbanks.pcen.PCEN.forward",
    "استيرويد_فيلتيربانكس_بسين_أسّي_موفينج_متوسط": "asteroid_filterbanks.pcen.ExponentialMovingAverage",
    "استيرويد_فيلتيربانكس_بسين_أسّي_موفينج_متوسط_ضبط_ويغتس": "asteroid_filterbanks.pcen.ExponentialMovingAverage.set_weights",
    "استيرويد_فيلتيربانكس_بسين_أسّي_موفينج_متوسط_فوروارد": "asteroid_filterbanks.pcen.ExponentialMovingAverage.forward",
    "استيرويد_فيلتيربانكس_بسين_ترينابل_باراميتيرس": "asteroid_filterbanks.pcen.TrainableParameters",
    "استيرويد_فيلتيربانكس_بسين_ستاتيفول_PCEN": "asteroid_filterbanks.pcen.StatefulPCEN",
    "استيرويد_فيلتيربانكس_بسين_ستاتيفول_PCEN_فروم_بسين": "asteroid_filterbanks.pcen.StatefulPCEN.from_pcen",
    "استيرويد_فيلتيربانكس_بسين_ستاتيفول_PCEN_فوروارد": "asteroid_filterbanks.pcen.StatefulPCEN.forward",
    "استيرويد_فيلتيربانكس_ترانسفورمس_إلى_تورتش_كومبليكس": "asteroid_filterbanks.transforms.to_torch_complex",
    "استيرويد_فيلتيربانكس_ترانسفورمس_إلى_تورتشاوديو": "asteroid_filterbanks.transforms.to_torchaudio",
    "استيرويد_فيلتيربانكس_ترانسفورمس_إلى_نومبي": "asteroid_filterbanks.transforms.to_numpy",
    "استيرويد_فيلتيربانكس_ترانسفورمس_ابلي_ريل_ماسك": "asteroid_filterbanks.transforms.apply_real_mask",
    "استيرويد_فيلتيربانكس_ترانسفورمس_ابلي_كومبليكس_ماسك": "asteroid_filterbanks.transforms.apply_complex_mask",
    "استيرويد_فيلتيربانكس_ترانسفورمس_ابلي_ماج_ماسك": "asteroid_filterbanks.transforms.apply_mag_mask",
    "استيرويد_فيلتيربانكس_ترانسفورمس_انجل": "asteroid_filterbanks.transforms.angle",
    "استيرويد_فيلتيربانكس_ترانسفورمس_تشيك_تورتشاوديو_كومبليكس": "asteroid_filterbanks.transforms.check_torchaudio_complex",
    "استيرويد_فيلتيربانكس_ترانسفورمس_تشيك_كومبليكس": "asteroid_filterbanks.transforms.check_complex",
    "استيرويد_فيلتيربانكس_ترانسفورمس_ريم": "asteroid_filterbanks.transforms.reim",
    "استيرويد_فيلتيربانكس_ترانسفورمس_سينتيرفريق_كوريكتيون": "asteroid_filterbanks.transforms.centerfreq_correction",
    "استيرويد_فيلتيربانكس_ترانسفورمس_فاس_سينتيرفريق_كوريكتيون": "asteroid_filterbanks.transforms.phase_centerfreq_correction",
    "استيرويد_فيلتيربانكس_ترانسفورمس_فروم_تورتش_كومبليكس": "asteroid_filterbanks.transforms.from_torch_complex",
    "استيرويد_فيلتيربانكس_ترانسفورمس_فروم_تورتشاوديو": "asteroid_filterbanks.transforms.from_torchaudio",
    "استيرويد_فيلتيربانكس_ترانسفورمس_فروم_ماجفاس": "asteroid_filterbanks.transforms.from_magphase",
    "استيرويد_فيلتيربانكس_ترانسفورمس_فروم_نومبي": "asteroid_filterbanks.transforms.from_numpy",
    "استيرويد_فيلتيربانكس_ترانسفورمس_ماج": "asteroid_filterbanks.transforms.mag",
    "استيرويد_فيلتيربانكس_ترانسفورمس_ماجريم": "asteroid_filterbanks.transforms.magreim",
    "استيرويد_فيلتيربانكس_ترانسفورمس_ماجفاس": "asteroid_filterbanks.transforms.magphase",
    "استيرويد_فيلتيربانكس_ترانسفورمس_مول_ك": "asteroid_filterbanks.transforms.mul_c",
    "استيرويد_فيلتيربانكس_ترانسفورمس_هل_استيرويد_كومبليكس": "asteroid_filterbanks.transforms.is_asteroid_complex",
    "استيرويد_فيلتيربانكس_ترانسفورمس_هل_تورتشاوديو_كومبليكس": "asteroid_filterbanks.transforms.is_torchaudio_complex",
    "استيرويد_فيلتيربانكس_تورتش_ستفت_فب_تورتش_ستفتفب": "asteroid_filterbanks.torch_stft_fb.TorchSTFTFB",
    "استيرويد_فيلتيربانكس_تورتش_ستفت_فب_تورتش_ستفتفب_بر_اناليسيس": "asteroid_filterbanks.torch_stft_fb.TorchSTFTFB.pre_analysis",
    "استيرويد_فيلتيربانكس_تورتش_ستفت_فب_تورتش_ستفتفب_بر_سينثيسيس": "asteroid_filterbanks.torch_stft_fb.TorchSTFTFB.pre_synthesis",
    "استيرويد_فيلتيربانكس_تورتش_ستفت_فب_تورتش_ستفتفب_بوست_اناليسيس": "asteroid_filterbanks.torch_stft_fb.TorchSTFTFB.post_analysis",
    "استيرويد_فيلتيربانكس_تورتش_ستفت_فب_تورتش_ستفتفب_بوست_سينثيسيس": "asteroid_filterbanks.torch_stft_fb.TorchSTFTFB.post_synthesis",
    "استيرويد_فيلتيربانكس_تورتش_ستفت_فب_تورتش_ستفتفب_فروم_تورتش_ارجس": "asteroid_filterbanks.torch_stft_fb.TorchSTFTFB.from_torch_args",
    "استيرويد_فيلتيربانكس_تورتش_ستفت_فب_حشو_كل_شابيس": "asteroid_filterbanks.torch_stft_fb.pad_all_shapes",
    "استيرويد_فيلتيربانكس_تورتش_ستفت_فب_سكوار_ولا": "asteroid_filterbanks.torch_stft_fb.square_ola",
    "استيرويد_فيلتيربانكس_تورتش_ستفت_فب_ولا_ويث_وديف": "asteroid_filterbanks.torch_stft_fb.ola_with_wdiv",
    "استيرويد_فيلتيربانكس_جلب": "asteroid_filterbanks.get",
    "استيرويد_فيلتيربانكس_ديبريكاتيون_فيسيبل_ديبريكاتيون_وارنينج": "asteroid_filterbanks.deprecation.VisibleDeprecationWarning",
    "استيرويد_فيلتيربانكس_ديبريكاتيون_مارك_ديبريكاتيد": "asteroid_filterbanks.deprecation.mark_deprecated",
    "استيرويد_فيلتيربانكس_ريجيستير_فيلتيربانك": "asteroid_filterbanks.register_filterbank",
    "استيرويد_فيلتيربانكس_ستفت_فب_بيرفيكت_سينثيسيس_نافذة": "asteroid_filterbanks.stft_fb.perfect_synthesis_window",
    "استيرويد_فيلتيربانكس_ستفت_فب_ستفتفب": "asteroid_filterbanks.stft_fb.STFTFB",
    "استيرويد_فيلتيربانكس_ستفت_فب_ستفتفب_فيلتيرس": "asteroid_filterbanks.stft_fb.STFTFB.filters",
    "استيرويد_فيلتيربانكس_سكريبتينج_سكريبت_يف_تراسينج": "asteroid_filterbanks.scripting.script_if_tracing",
    "استيرويد_فيلتيربانكس_سكريبتينج_هل_تراسينج": "asteroid_filterbanks.scripting.is_tracing",
    "استيرويد_فيلتيربانكس_فري_فب_فري_FB": "asteroid_filterbanks.free_fb.FreeFB",
    "استيرويد_فيلتيربانكس_فري_فب_فري_FB_فيلتيرس": "asteroid_filterbanks.free_fb.FreeFB.filters",
    "استيرويد_فيلتيربانكس_ماك_ينك_ديك": "asteroid_filterbanks.make_enc_dec",
    "استيرويد_فيلتيربانكس_مولتيفاس_جاماتون_فب_جاماتون_يمبولس_ريسبونس": "asteroid_filterbanks.multiphase_gammatone_fb.gammatone_impulse_response",
    "استيرويد_فيلتيربانكس_مولتيفاس_جاماتون_فب_جينيرات_مبجتف": "asteroid_filterbanks.multiphase_gammatone_fb.generate_mpgtf",
    "استيرويد_فيلتيربانكس_مولتيفاس_جاماتون_فب_فريق_هز_2_يرب_سكال": "asteroid_filterbanks.multiphase_gammatone_fb.freq_hz_2_erb_scale",
    "استيرويد_فيلتيربانكس_مولتيفاس_جاماتون_فب_مولتيفاس_جاماتون_FB": "asteroid_filterbanks.multiphase_gammatone_fb.MultiphaseGammatoneFB",
    "استيرويد_فيلتيربانكس_مولتيفاس_جاماتون_فب_مولتيفاس_جاماتون_FB_فيلتيرس": "asteroid_filterbanks.multiphase_gammatone_fb.MultiphaseGammatoneFB.filters",
    "استيرويد_فيلتيربانكس_مولتيفاس_جاماتون_فب_نورماليز_فيلتيرس": "asteroid_filterbanks.multiphase_gammatone_fb.normalize_filters",
    "استيرويد_فيلتيربانكس_مولتيفاس_جاماتون_فب_يرب_سكال_2_فريق_هز": "asteroid_filterbanks.multiphase_gammatone_fb.erb_scale_2_freq_hz",
    "استيرويد_فيلتيربانكس_ميلجرام_فب_ميل_جرام_FB": "asteroid_filterbanks.melgram_fb.MelGramFB",
    "استيرويد_فيلتيربانكس_ميلجرام_فب_ميل_جرام_FB_بوست_اناليسيس": "asteroid_filterbanks.melgram_fb.MelGramFB.post_analysis",
    "استيرويد_فيلتيربانكس_ميلجرام_فب_ميل_جرام_FB_جلب_إعداد": "asteroid_filterbanks.melgram_fb.MelGramFB.get_config",
    "استيرويد_فيلتيربانكس_ميلجرام_فب_ميل_سكال": "asteroid_filterbanks.melgram_fb.MelScale",
    "استيرويد_فيلتيربانكس_ميلجرام_فب_ميل_سكال_فوروارد": "asteroid_filterbanks.melgram_fb.MelScale.forward",
    "استيرويد_فيلتيربانكس_ينك_ديك_باتش_باكيد_1_د_كونف": "asteroid_filterbanks.enc_dec.batch_packed_1d_conv",
    "استيرويد_فيلتيربانكس_ينك_ديك_ديكودير": "asteroid_filterbanks.enc_dec.Decoder",
    "استيرويد_فيلتيربانكس_ينك_ديك_ديكودير_بينف_من": "asteroid_filterbanks.enc_dec.Decoder.pinv_of",
    "استيرويد_فيلتيربانكس_ينك_ديك_ديكودير_فوروارد": "asteroid_filterbanks.enc_dec.Decoder.forward",
    "استيرويد_فيلتيربانكس_ينك_ديك_فيلتيربانك": "asteroid_filterbanks.enc_dec.Filterbank",
    "استيرويد_فيلتيربانكس_ينك_ديك_فيلتيربانك_بر_اناليسيس": "asteroid_filterbanks.enc_dec.Filterbank.pre_analysis",
    "استيرويد_فيلتيربانكس_ينك_ديك_فيلتيربانك_بر_سينثيسيس": "asteroid_filterbanks.enc_dec.Filterbank.pre_synthesis",
    "استيرويد_فيلتيربانكس_ينك_ديك_فيلتيربانك_بوست_اناليسيس": "asteroid_filterbanks.enc_dec.Filterbank.post_analysis",
    "استيرويد_فيلتيربانكس_ينك_ديك_فيلتيربانك_بوست_سينثيسيس": "asteroid_filterbanks.enc_dec.Filterbank.post_synthesis",
    "استيرويد_فيلتيربانكس_ينك_ديك_فيلتيربانك_جلب_إعداد": "asteroid_filterbanks.enc_dec.Filterbank.get_config",
    "استيرويد_فيلتيربانكس_ينك_ديك_فيلتيربانك_فوروارد": "asteroid_filterbanks.enc_dec.Filterbank.forward",
    "استيرويد_فيلتيربانكس_ينك_ديك_فيلتيربانك_فيلتيرس": "asteroid_filterbanks.enc_dec.Filterbank.filters",
    "استيرويد_فيلتيربانكس_ينك_ديك_مولتيشاب_كونف_1_د": "asteroid_filterbanks.enc_dec.multishape_conv1d",
    "استيرويد_فيلتيربانكس_ينك_ديك_مولتيشاب_كونف_بدّل_1_د": "asteroid_filterbanks.enc_dec.multishape_conv_transpose1d",
    "استيرويد_فيلتيربانكس_ينك_ديك_ينكودير": "asteroid_filterbanks.enc_dec.Encoder",
    "استيرويد_فيلتيربانكس_ينك_ديك_ينكودير_بينف_من": "asteroid_filterbanks.enc_dec.Encoder.pinv_of",
    "استيرويد_فيلتيربانكس_ينك_ديك_ينكودير_فوروارد": "asteroid_filterbanks.enc_dec.Encoder.forward",
}

ASTEROID_FILTERBANKS_CONSTS = {
}

IMPORT_MODULES = ['asteroid_filterbanks', 'asteroid_filterbanks.analytic_free_fb', 'asteroid_filterbanks.deprecation', 'asteroid_filterbanks.enc_dec', 'asteroid_filterbanks.free_fb', 'asteroid_filterbanks.griffin_lim', 'asteroid_filterbanks.melgram_fb', 'asteroid_filterbanks.multiphase_gammatone_fb', 'asteroid_filterbanks.param_sinc_fb', 'asteroid_filterbanks.pcen', 'asteroid_filterbanks.scripting', 'asteroid_filterbanks.stft_fb', 'asteroid_filterbanks.torch_stft_fb', 'asteroid_filterbanks.transforms']
IMPORT_CHECK = r"(?<![\w.])(?:asteroid_filterbanks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASTEROID_FILTERBANKS_HELP = [
    "# asteroid_filterbanks - مكتبة asteroid_filterbanks للغة APL",
]

_ASTEROID_FILTERBANKS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asteroid_filterbanks_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASTEROID_FILTERBANKS_CONSTS:
        return ASTEROID_FILTERBANKS_CONSTS[word]
    if word in ASTEROID_FILTERBANKS_FUNCS:
        return ASTEROID_FILTERBANKS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASTEROID_FILTERBANKS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASTEROID_FILTERBANKS_TOKEN.sub(_asteroid_filterbanks_replace, text)
