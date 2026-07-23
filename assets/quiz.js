/**
 * learning-linux quiz widget
 *
 * Usage in lesson HTML:
 *
 *   <div class="quiz" data-answer="2">
 *     <p class="quiz-question">What command lists all network namespaces?</p>
 *     <ul class="quiz-options">
 *       <li class="quiz-option" data-index="0">ip link show</li>
 *       <li class="quiz-option" data-index="1">netstat -rn</li>
 *       <li class="quiz-option" data-index="2">ip netns list</li>
 *       <li class="quiz-option" data-index="3">ss -tulnp</li>
 *     </ul>
 *     <div class="quiz-feedback" data-correct="Correct. ip netns list shows all named network namespaces."
 *          data-incorrect="Not quite. Try again — which ip subcommand deals with namespaces?">
 *     </div>
 *   </div>
 *
 * Options must have equal word count where practical (see NOTES.md).
 * data-answer is the 0-based index of the correct option.
 */

(function () {
  'use strict';

  function initQuiz(quizEl) {
    var correctIndex = parseInt(quizEl.getAttribute('data-answer'), 10);
    var options = quizEl.querySelectorAll('.quiz-option');
    var feedback = quizEl.querySelector('.quiz-feedback');
    var answered = false;

    options.forEach(function (opt) {
      opt.addEventListener('click', function () {
        if (answered) return;
        answered = true;

        var selected = parseInt(opt.getAttribute('data-index'), 10);
        var isCorrect = selected === correctIndex;

        // Mark all options
        options.forEach(function (o) {
          o.classList.add('disabled');
          if (parseInt(o.getAttribute('data-index'), 10) === correctIndex) {
            o.classList.add('correct');
          }
        });

        if (!isCorrect) {
          opt.classList.add('incorrect');
        }

        // Show feedback
        if (feedback) {
          var msg = isCorrect
            ? feedback.getAttribute('data-correct')
            : feedback.getAttribute('data-incorrect');
          feedback.textContent = msg;
          feedback.className = 'quiz-feedback show ' + (isCorrect ? 'correct' : 'incorrect');
        }
      });
    });
  }

  // Allow retry
  function addRetry(quizEl) {
    var feedback = quizEl.querySelector('.quiz-feedback');
    if (!feedback) return;

    var retryBtn = document.createElement('button');
    retryBtn.textContent = 'Try again';
    retryBtn.style.cssText =
      'margin-top:0.5rem;font-size:0.82rem;padding:0.3rem 0.8rem;cursor:pointer;' +
      'border:1px solid #ccc;border-radius:3px;background:white;font-family:var(--font-sans)';

    retryBtn.addEventListener('click', function () {
      var options = quizEl.querySelectorAll('.quiz-option');
      options.forEach(function (o) {
        o.classList.remove('correct', 'incorrect', 'disabled');
      });
      feedback.className = 'quiz-feedback';
      feedback.textContent = '';
      // Re-init
      initQuiz(quizEl);
    });

    feedback.parentNode.insertBefore(retryBtn, feedback.nextSibling);
  }

  function init() {
    var quizzes = document.querySelectorAll('.quiz');
    quizzes.forEach(function (q) {
      initQuiz(q);
      addRetry(q);
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
