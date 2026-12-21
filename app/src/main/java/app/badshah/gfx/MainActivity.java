package app.badshah.gfx;

import android.app.Activity;
import android.content.SharedPreferences;
import android.graphics.Typeface;
import android.os.Bundle;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.Switch;
import android.widget.TextView;

public final class MainActivity extends Activity {
    private static final String PREFS = "badshah_settings";
    private SharedPreferences preferences;
    private LinearLayout content;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        preferences = getSharedPreferences(PREFS, MODE_PRIVATE);
        showHome();
    }

    private int dp(float value) {
        return (int) (value * getResources().getDisplayMetrics().density + 0.5f);
    }

    private TextView text(String value, int size, boolean bold) {
        TextView view = new TextView(this);
        view.setText(value);
        view.setTextSize(size);
        view.setTextColor(0xFF202124);
        if (bold) view.setTypeface(Typeface.DEFAULT, Typeface.BOLD);
        view.setPadding(0, dp(8), 0, dp(8));
        return view;
    }

    private Button button(String label, Runnable action) {
        Button button = new Button(this);
        button.setText(label);
        button.setAllCaps(false);
        button.setOnClickListener(v -> action.run());
        return button;
    }

    private void beginScreen(String heading) {
        ScrollView scroll = new ScrollView(this);
        content = new LinearLayout(this);
        content.setOrientation(LinearLayout.VERTICAL);
        content.setPadding(dp(24), dp(28), dp(24), dp(24));
        scroll.addView(content);
        setContentView(scroll);
        content.addView(text("BADSHAH GFX", 26, true));
        content.addView(text(heading, 18, true));
    }

    private void showHome() {
        beginScreen("Graphics utility");
        content.addView(text("Welcome. This is the rebuilt application shell.", 16, false));
        content.addView(text("Settings are stored on this device.", 14, false));
        content.addView(button("Open Settings", this::showSettings));
        content.addView(text("This rebuild does not modify game memory, game files, hit registration, or anti-cheat systems.", 13, false));
    }

    private void showSettings() {
        beginScreen("Settings");
        Switch crosshair = new Switch(this);
        crosshair.setText("Crosshair");
        crosshair.setTextSize(17);
        crosshair.setChecked(preferences.getBoolean("crosshair_enabled", false));
        crosshair.setOnCheckedChangeListener((button, checked) ->
                preferences.edit().putBoolean("crosshair_enabled", checked).apply());
        content.addView(crosshair);

        Switch magic = new Switch(this);
        magic.setText("Magic");
        magic.setTextSize(17);
        magic.setChecked(preferences.getBoolean("magic_enabled", false));
        magic.setOnCheckedChangeListener((button, checked) ->
                preferences.edit().putBoolean("magic_enabled", checked).apply());
        content.addView(magic);

        content.addView(text("These switches currently save display preferences only. They do not activate game modifications.", 13, false));
        content.addView(button("Back", this::showHome));
    }
}
