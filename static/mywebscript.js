const translations = {
    ar: {
        title: "Pulse | Emotion Analysis",
        switchLanguage: "Switch language to English",
        topbarNote: "مساحة آمنة للتعبير",
        eyebrow: "الذكاء العاطفي، ببساطة",
        heroTitleFirst: "ما الشعور الذي",
        heroTitleSecond: "تحمله كلماتك؟",
        heroDescription: "اكتب ما يدور في بالك، ودع الذكاء الاصطناعي يساعدك على فهم المشاعر التي يعكسها النص.",
        workspaceLabel: "أداة تحليل المشاعر",
        stepOne: "الخطوة ١",
        inputTitle: "اكتب أو الصق نصك",
        languageSupport: "يدعم العربية والإنجليزية",
        inputLabel: "النص المراد تحليل مشاعره",
        placeholder: "مثال: أشعر بالامتنان لكل الأشياء الجميلة في حياتي...",
        onDemand: "نصك يُحلّل عند الطلب فقط",
        examplesLabel: "أمثلة سريعة",
        tryExample: "جرّب مثالًا:",
        exampleJoy: "سعادة",
        exampleFear: "قلق",
        exampleGratitude: "امتنان",
        analyze: "حلّل مشاعري",
        analyzing: "جارٍ تحليل المشاعر...",
        privacy: "يُرسل النص إلى OpenAI لإجراء التحليل، ولا يظهر مفتاح API في المتصفح.",
        stepTwo: "الخطوة ٢",
        resultTitle: "خريطة مشاعرك",
        emptyTitle: "مشاعرك تستحق أن تُفهم",
        emptyLineOne: "اكتب نصًا واضغط «حلّل مشاعري»",
        emptyLineTwo: "لتظهر لك قراءة لمشاعره.",
        disclaimer: "النتائج تقديرية، وقد لا تعبّر عن كامل سياق النص.",
        footerBrand: "Pulse",
        footerTagline: "مساحة صغيرة لفهم أكبر",
        footerCredit: "تحليل المشاعر بواسطة الذكاء الاصطناعي",
        characterCount: (count) => `${count} / ٢٠٠٠ حرف`,
        loading: "نقرأ ما بين الكلمات...",
        networkError: "تعذّر الاتصال بالخادم. تحقق من اتصالك وحاول مجددًا.",
        errors: {
            invalid_json: "أرسل الطلب بصيغة JSON صحيحة.",
            empty_text: "أدخل نصًا لتحليله.",
            text_too_long: "يجب ألا يتجاوز النص ٢٠٠٠ حرف.",
            missing_key: "مفتاح OpenAI غير مضبوط. أضف OPENAI_API_KEY إلى ملف .env ثم أعد تشغيل التطبيق.",
            openai_error: "تعذّر الاتصال بخدمة OpenAI. تحقق من مفتاح API والاتصال ورصيد الحساب.",
            invalid_response: "أعاد نموذج OpenAI استجابة غير صالحة. حاول مرة أخرى.",
            invalid_text: "أدخل نصًا صالحًا لتحليله."
        },
        errorTitle: "لم نتمكن من إكمال التحليل",
        dominantCaption: "الشعور الأبرز",
        emotions: {
            anger: "الغضب",
            disgust: "الاشمئزاز",
            fear: "الخوف",
            joy: "السعادة",
            sadness: "الحزن"
        },
        examples: {
            joy: "أشعر بسعادة كبيرة لأنني نجحت في تحقيق هدفي.",
            fear: "أشعر بالقلق من التغيير القادم ولا أعرف ماذا أفعل.",
            gratitude: "أنا ممتن جدًا لكل من وقف بجانبي."
        }
    },
    en: {
        title: "Pulse | Emotion Analysis",
        switchLanguage: "تغيير اللغة إلى العربية",
        topbarNote: "A safe space to express",
        eyebrow: "Emotional intelligence, made simple",
        heroTitleFirst: "What emotion",
        heroTitleSecond: "do your words hold?",
        heroDescription: "Write what's on your mind, and let AI help you understand the emotions behind your words.",
        workspaceLabel: "Emotion analysis tool",
        stepOne: "STEP 1",
        inputTitle: "Write or paste your text",
        languageSupport: "Arabic & English supported",
        inputLabel: "Text to analyze",
        placeholder: "Example: I'm grateful for all the wonderful things in my life...",
        onDemand: "Your text is analyzed only when you choose",
        examplesLabel: "Quick examples",
        tryExample: "Try an example:",
        exampleJoy: "Joy",
        exampleFear: "Anxiety",
        exampleGratitude: "Gratitude",
        analyze: "Analyze my emotions",
        analyzing: "Analyzing emotions...",
        privacy: "Your text is sent to OpenAI for analysis. Your API key is never exposed in the browser.",
        stepTwo: "STEP 2",
        resultTitle: "Your emotion map",
        emptyTitle: "Your emotions deserve to be understood",
        emptyLineOne: "Write something and select “Analyze my emotions”",
        emptyLineTwo: "to see what feelings it may express.",
        disclaimer: "Results are estimates and may not capture the full context of your text.",
        footerBrand: "Pulse",
        footerTagline: "A little space for greater understanding",
        footerCredit: "Emotion analysis powered by AI",
        characterCount: (count) => `${count} / 2,000 characters`,
        loading: "Reading between the lines...",
        networkError: "Could not connect to the server. Check your connection and try again.",
        errors: {
            invalid_json: "Send the request as valid JSON.",
            empty_text: "Enter some text to analyze.",
            text_too_long: "Text must be 2,000 characters or fewer.",
            missing_key: "OpenAI is not configured. Add OPENAI_API_KEY to .env and restart the app.",
            openai_error: "Could not reach OpenAI. Check your API key, connection, and account billing.",
            invalid_response: "OpenAI returned an invalid response. Please try again.",
            invalid_text: "Enter valid text to analyze."
        },
        errorTitle: "We couldn't complete the analysis",
        dominantCaption: "Dominant emotion",
        emotions: {
            anger: "Anger",
            disgust: "Disgust",
            fear: "Fear",
            joy: "Joy",
            sadness: "Sadness"
        },
        examples: {
            joy: "I feel so happy that I achieved my goal.",
            fear: "I'm anxious about the upcoming change and don't know what to do.",
            gratitude: "I'm truly grateful to everyone who stood by me."
        }
    }
};

const emotionColors = {
    anger: "#e66f67",
    disgust: "#78a991",
    fear: "#9b8ad1",
    joy: "#e9b653",
    sadness: "#7195c6"
};

const form = document.getElementById("analysis-form");
const textInput = document.getElementById("textToAnalyze");
const characterCount = document.getElementById("char-count");
const analyzeButton = document.getElementById("analyze-button");
const resultPanel = document.getElementById("result-panel");
const resultContent = document.getElementById("result-content");
const buttonLabel = analyzeButton.querySelector(".button-label");
const languageToggle = document.getElementById("language-toggle");
const workspace = document.querySelector(".workspace");
const examples = document.querySelector(".examples");

let language = localStorage.getItem("pulse-language") === "en" ? "en" : "ar";
let currentState = { type: "empty" };

function currentTranslations() {
    return translations[language];
}

function updateCharacterCount() {
    const locale = language === "ar" ? "ar" : "en";
    characterCount.textContent = currentTranslations().characterCount(
        textInput.value.length.toLocaleString(locale)
    );
}

function showError(code) {
    currentState = { type: "error", code };
    resultContent.replaceChildren();

    const error = document.createElement("div");
    error.className = "error-state";
    error.setAttribute("role", "alert");

    const mark = document.createElement("span");
    mark.className = "error-mark";
    mark.textContent = "!";

    const title = document.createElement("h3");
    title.textContent = currentTranslations().errorTitle;

    const description = document.createElement("p");
    description.textContent = currentTranslations().errors[code] || currentTranslations().networkError;
    error.append(mark, title, description);
    resultContent.append(error);
}

function showResults(result) {
    currentState = { type: "results", result };
    resultContent.replaceChildren();
    const labels = currentTranslations().emotions;
    const locale = language === "ar" ? "ar" : "en";
    const dominant = result.dominant_emotion;
    const summary = document.createElement("div");
    summary.className = "dominant-result";

    const icon = document.createElement("span");
    icon.className = "dominant-icon";
    icon.style.setProperty("--emotion-color", emotionColors[dominant]);
    icon.textContent = "✦";

    const text = document.createElement("div");
    const caption = document.createElement("span");
    caption.className = "dominant-caption";
    caption.textContent = currentTranslations().dominantCaption;
    const name = document.createElement("strong");
    name.textContent = labels[dominant];
    text.append(caption, name);
    summary.append(icon, text);

    const scores = document.createElement("div");
    scores.className = "emotion-list";
    for (const [emotion, label] of Object.entries(labels)) {
        const row = document.createElement("div");
        row.className = "emotion-row";

        const heading = document.createElement("div");
        heading.className = "emotion-row-heading";
        const title = document.createElement("span");
        title.textContent = label;
        const percent = document.createElement("span");
        percent.textContent = `${Math.round(result[emotion] * 100).toLocaleString(locale)}%`;
        heading.append(title, percent);

        const track = document.createElement("div");
        track.className = "score-track";
        const fill = document.createElement("div");
        fill.className = "score-fill";
        fill.style.setProperty("--score", `${result[emotion] * 100}%`);
        fill.style.setProperty("--emotion-color", emotionColors[emotion]);
        track.append(fill);
        row.append(heading, track);
        scores.append(row);
    }

    resultContent.append(summary, scores);
}

function renderEmptyState() {
    currentState = { type: "empty" };
    resultContent.replaceChildren();
    const empty = document.createElement("div");
    empty.className = "empty-state";

    const illustration = document.createElement("div");
    illustration.className = "empty-illustration";
    illustration.setAttribute("aria-hidden", "true");
    illustration.innerHTML = '<span class="empty-face"><span class="face-eyes"></span><span class="face-smile"></span></span><span class="empty-star star-a">✦</span><span class="empty-star star-b">✧</span>';

    const title = document.createElement("h3");
    title.textContent = currentTranslations().emptyTitle;
    const description = document.createElement("p");
    const lineOne = document.createElement("span");
    lineOne.textContent = currentTranslations().emptyLineOne;
    const lineTwo = document.createElement("span");
    lineTwo.textContent = currentTranslations().emptyLineTwo;
    description.append(lineOne, document.createElement("br"), lineTwo);

    empty.append(illustration, title, description);
    resultContent.append(empty);
}

function applyLanguage() {
    const copy = currentTranslations();
    document.documentElement.lang = language;
    document.documentElement.dir = language === "ar" ? "rtl" : "ltr";
    document.title = copy.title;
    document.getElementById("brand-link").setAttribute(
        "aria-label",
        language === "ar" ? "نبض، الصفحة الرئيسية" : "Pulse, home"
    );
    document.querySelectorAll("[data-i18n]").forEach((element) => {
        const key = element.dataset.i18n;
        element.textContent = copy[key];
    });
    document.querySelectorAll("[data-i18n-aria]").forEach((element) => {
        element.setAttribute("aria-label", copy[element.dataset.i18nAria]);
    });
    workspace.setAttribute("aria-label", copy.workspaceLabel);
    textInput.placeholder = copy.placeholder;
    languageToggle.textContent = language === "ar" ? "EN" : "عربي";
    languageToggle.setAttribute("aria-label", copy.switchLanguage);
    document.querySelectorAll(".example-chip").forEach((button) => {
        button.dataset.example = copy.examples[button.dataset.exampleKey];
    });
    updateCharacterCount();
    if (analyzeButton.disabled) {
        buttonLabel.textContent = copy.analyzing;
    }

    if (currentState.type === "results") {
        showResults(currentState.result);
    } else if (currentState.type === "error") {
        showError(currentState.code);
    } else if (currentState.type === "loading") {
        showLoading();
    } else {
        renderEmptyState();
    }
}

function showLoading() {
    currentState = { type: "loading" };
    resultContent.replaceChildren();
    const loading = document.createElement("div");
    loading.className = "loading-state";
    const loader = document.createElement("span");
    loader.className = "loader";
    loader.setAttribute("aria-hidden", "true");
    const loadingText = document.createElement("p");
    loadingText.textContent = currentTranslations().loading;
    loading.append(loader, loadingText);
    resultContent.append(loading);
}

textInput.addEventListener("input", updateCharacterCount);

languageToggle.addEventListener("click", () => {
    language = language === "ar" ? "en" : "ar";
    localStorage.setItem("pulse-language", language);
    applyLanguage();
});

document.querySelectorAll(".example-chip").forEach((button) => {
    button.addEventListener("click", () => {
        textInput.value = button.dataset.example;
        updateCharacterCount();
        textInput.focus();
    });
});

form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const text = textInput.value.trim();
    if (!text) {
        textInput.focus();
        showError("empty_text");
        return;
    }

    analyzeButton.disabled = true;
    buttonLabel.textContent = currentTranslations().analyzing;
    resultPanel.setAttribute("aria-busy", "true");
    showLoading();

    try {
        const response = await fetch("/emotionDetector", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-UI-Language": language
            },
            body: JSON.stringify({ text })
        });
        const data = await response.json();
        if (!response.ok) {
            throw new Error(data.code || "network_error");
        }
        showResults(data);
    } catch (error) {
        showError(translations[language].errors[error.message] ? error.message : "network_error");
    } finally {
        analyzeButton.disabled = false;
        buttonLabel.textContent = currentTranslations().analyze;
        resultPanel.setAttribute("aria-busy", "false");
    }
});

applyLanguage();
