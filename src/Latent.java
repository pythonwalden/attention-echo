package cn.huangzhenyang.latent;

import android.app.*;
import android.appwidget.*;
import android.content.*;
import android.widget.RemoteViews;

public class Latent extends AppWidgetProvider {
  static final String SWITCH = "cn.huangzhenyang.latent.SWITCH";

  public void onReceive(Context c, Intent i) {
    if (!SWITCH.equals(i.getAction())) {
      super.onReceive(c, i);
      return;
    }
    int id = i.getIntExtra("widget", -1);
    if (id >= 0) draw(c, AppWidgetManager.getInstance(c), id, true);
  }

  public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
    for (int id : ids) draw(c, m, id, false);
  }

  public void onDeleted(Context c, int[] ids) {
    for (int id : ids) c.getSharedPreferences("layers", 0).edit().remove("" + id).apply();
  }

  void draw(Context c, AppWidgetManager m, int id, boolean next) {
    SharedPreferences prefs = c.getSharedPreferences("layers", 0);
    boolean second = prefs.getBoolean("" + id, false) ^ next;
    if (next) prefs.edit().putBoolean("" + id, second).apply();
    RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.art);
    v.setImageViewResource(R.id.art, second ? R.drawable.layer1 : R.drawable.layer0);
    Intent i = new Intent(c, Latent.class).setAction(SWITCH).putExtra("widget", id);
    v.setOnClickPendingIntent(
        R.id.art,
        PendingIntent.getBroadcast(c, id, i, 0x04000000 | PendingIntent.FLAG_UPDATE_CURRENT));
    m.updateAppWidget(id, v);
  }
}
