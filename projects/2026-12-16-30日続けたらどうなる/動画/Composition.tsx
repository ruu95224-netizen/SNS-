import React from "react";
import {
  AbsoluteFill,
  Composition,
  Easing,
  Sequence,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { loadFont } from "@remotion/google-fonts/ZenMaruGothic";

const { fontFamily } = loadFont("normal", {
  weights: ["500", "700", "900"],
  subsets: ["japanese"],
});

const NAVY = "#1F3A5F";
const IVORY = "#F7F3E8";
const GREEN = "#6FA58A";
const LGREEN = "#8DBBA3";

const FPS = 30;

export const MyComposition = () => (
  <Composition
    id="Ruru30Days01"
    component={Ruru30Days01}
    durationInFrames={15 * FPS}
    fps={FPS}
    width={1080}
    height={1920}
  />
);

// 文字がふわっと出る
const useIn = (delay = 0) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return spring({ frame: frame - delay, fps, config: { damping: 200 } });
};

const Line: React.FC<{
  children: React.ReactNode;
  delay?: number;
  size?: number;
  color?: string;
  weight?: number;
}> = ({ children, delay = 0, size = 84, color = NAVY, weight = 900 }) => {
  const p = useIn(delay);
  return (
    <div
      style={{
        fontSize: size,
        fontWeight: weight,
        color,
        lineHeight: 1.35,
        opacity: p,
        transform: `translateY(${(1 - p) * 30}px)`,
        textAlign: "center",
      }}
    >
      {children}
    </div>
  );
};

const Pill: React.FC<{ children: React.ReactNode; delay?: number; bg?: string }> = ({
  children,
  delay = 0,
  bg = GREEN,
}) => {
  const p = useIn(delay);
  return (
    <div
      style={{
        display: "inline-block",
        background: bg,
        color: IVORY,
        fontWeight: 900,
        fontSize: 56,
        padding: "14px 44px",
        borderRadius: 999,
        opacity: p,
        transform: `scale(${0.8 + p * 0.2})`,
      }}
    >
      {children}
    </div>
  );
};

// 週の札(カレンダーではなく、丸い札)
const WeekBadge: React.FC<{ label: string; delay?: number }> = ({ label, delay = 0 }) => {
  const p = useIn(delay);
  return (
    <div
      style={{
        position: "absolute",
        top: 250,
        left: 80,
        width: 230,
        height: 230,
        borderRadius: "50%",
        background: NAVY,
        color: IVORY,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        transform: `scale(${p}) rotate(${(1 - p) * -20}deg)`,
      }}
    >
      <div style={{ fontSize: 40, fontWeight: 700, color: LGREEN }}>WEEK</div>
      <div style={{ fontSize: 76, fontWeight: 900, lineHeight: 1 }}>{label}</div>
    </div>
  );
};

// 机でパソコン作業をする人(横向き)。headTilt=首を横に倒す角度、glow=首すじの光
const DeskPerson: React.FC<{ headTilt?: number; glow?: number; front?: boolean }> = ({
  headTilt = 0,
  glow = 0,
  front = false,
}) => {
  const frame = useCurrentFrame();
  const breathe = Math.sin(frame / 18) * 3;
  if (front) {
    // 正面向き:首を横に倒すのがわかるように
    return (
      <svg width={1080} height={1000} viewBox="0 0 1080 1000">
        {/* 椅子の背 */}
        <rect x={380} y={430} width={320} height={420} rx={60} fill={LGREEN} opacity={0.45} />
        {/* 胴体 */}
        <rect x={420} y={470 + breathe} width={240} height={330} rx={110} fill={IVORY} stroke={NAVY} strokeWidth={12} />
        {/* 肩から腕(ひざの上に置く) */}
        <path d={`M440 ${520 + breathe} Q 360 640 420 760`} stroke={NAVY} strokeWidth={34} strokeLinecap="round" fill="none" />
        <path d={`M640 ${520 + breathe} Q 720 640 660 760`} stroke={NAVY} strokeWidth={34} strokeLinecap="round" fill="none" />
        {/* 脚 */}
        <rect x={440} y={790} width={80} height={150} rx={40} fill={NAVY} />
        <rect x={560} y={790} width={80} height={150} rx={40} fill={NAVY} />
        {/* 首すじの光(のびている側) */}
        <ellipse cx={590} cy={455 + breathe} rx={70} ry={50} fill={GREEN} opacity={0.55 * glow} />
        {/* 頭:首の付け根を中心に回す */}
        <g transform={`rotate(${headTilt} 540 ${470 + breathe})`}>
          <rect x={518} y={400 + breathe} width={44} height={80} rx={22} fill={NAVY} />
          <circle cx={540} cy={320 + breathe} r={110} fill={IVORY} stroke={NAVY} strokeWidth={12} />
          {/* 目を閉じた顔(ゆったり) */}
          <path d={`M500 ${325 + breathe} q 14 12 28 0`} stroke={NAVY} strokeWidth={8} fill="none" strokeLinecap="round" />
          <path d={`M552 ${325 + breathe} q 14 12 28 0`} stroke={NAVY} strokeWidth={8} fill="none" strokeLinecap="round" />
        </g>
      </svg>
    );
  }
  // 横向き:机とノートパソコン
  return (
    <svg width={1080} height={1000} viewBox="0 0 1080 1000">
      {/* 机 */}
      <rect x={560} y={560} width={400} height={26} rx={13} fill={NAVY} />
      <rect x={900} y={586} width={26} height={360} rx={13} fill={NAVY} />
      {/* ノートパソコン */}
      <path d="M700 560 L760 400 L900 400 L850 560 Z" fill={LGREEN} stroke={NAVY} strokeWidth={10} strokeLinejoin="round" />
      <rect x={640} y={548} width={220} height={16} rx={8} fill={NAVY} />
      {/* 椅子 */}
      <rect x={250} y={440} width={40} height={300} rx={20} fill={LGREEN} />
      <rect x={250} y={700} width={260} height={36} rx={18} fill={LGREEN} />
      <rect x={360} y={736} width={30} height={200} rx={15} fill={LGREEN} />
      {/* 胴体 */}
      <rect x={300} y={430 + breathe} width={170} height={290} rx={85} fill={IVORY} stroke={NAVY} strokeWidth={12} />
      {/* 腕(キーボードへ) */}
      <path d={`M400 ${500 + breathe} Q 480 620 650 545`} stroke={NAVY} strokeWidth={32} strokeLinecap="round" fill="none" />
      {/* 脚 */}
      <path d="M420 700 L620 700 L620 930" stroke={NAVY} strokeWidth={60} strokeLinecap="round" strokeLinejoin="round" fill="none" />
      {/* 頭(少し前に出ている) */}
      <rect x={380} y={370 + breathe} width={40} height={80} rx={20} fill={NAVY} transform={`rotate(25 400 ${440 + breathe})`} />
      <circle cx={445} cy={320 + breathe} r={100} fill={IVORY} stroke={NAVY} strokeWidth={12} />
      <circle cx={505} cy={315 + breathe} r={10} fill={NAVY} />
    </svg>
  );
};

// 1. タイトル
const SceneTitle: React.FC = () => (
  <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", gap: 40, paddingBottom: 200 }}>
    <Pill>30日つづけたら、どうなる?</Pill>
    <div style={{ height: 30 }} />
    <Line delay={10} size={120}>首・肩の</Line>
    <Line delay={16} size={120}>ストレッチ</Line>
    <Line delay={28} size={56} weight={700} color={GREEN}>
      #1 デスクワークの人へ
    </Line>
  </AbsoluteFill>
);

// 2. いつやるか
const SceneWhen: React.FC = () => (
  <AbsoluteFill>
    <div style={{ position: "absolute", top: 230, width: "100%" }}>
      <DeskPerson />
    </div>
    <div style={{ position: "absolute", top: 1280, width: "100%" }}>
      <Line size={88}>昼休みと、仕事おわり。</Line>
      <div style={{ height: 30 }} />
      <div style={{ textAlign: "center" }}>
        <Pill delay={14} bg={NAVY}>1日2回だけ</Pill>
      </div>
    </div>
  </AbsoluteFill>
);

// 3. 1週目:首を横にゆっくり倒す
const SceneWeek1: React.FC = () => {
  const frame = useCurrentFrame();
  // 0→倒す(ゆっくり)→保つ→戻す
  const tilt = interpolate(frame, [15, 55, 115, 145], [0, 22, 22, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.inOut(Easing.cubic),
  });
  const glow = interpolate(frame, [40, 60, 110, 140], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const showSecond = frame >= 70;
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", top: 230, width: "100%" }}>
        <DeskPerson front headTilt={-tilt} glow={glow} />
      </div>
      <WeekBadge label="1" />
      <div style={{ position: "absolute", top: 1280, width: "100%" }}>
        {!showSecond ? (
          <Line size={88}>首を横に、ゆっくり倒す。</Line>
        ) : (
          <Sequence from={70} layout="none">
            <Line size={88}>
              <span style={{ color: GREEN }}>痛くない範囲</span>でOK。
            </Line>
          </Sequence>
        )}
      </div>
    </AbsoluteFill>
  );
};

// 4. 問いかけ
const SceneQuestion: React.FC = () => (
  <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", paddingBottom: 200 }}>
    <Line size={92}>4週間つづけたら、</Line>
    <Line delay={10} size={92}>
      首の痛みは<span style={{ color: GREEN }}>どうなる?</span>
    </Line>
    <div style={{ height: 70 }} />
    <Line delay={30} size={60} weight={700}>
      研究の答えは、最後に。
    </Line>
  </AbsoluteFill>
);

export const Ruru30Days01: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  // 下の進み具合バー(30日の歩み)
  const progress = frame / durationInFrames;
  return (
    <AbsoluteFill style={{ background: IVORY, fontFamily }}>
      {/* 方眼ではなく、うすいドット */}
      <AbsoluteFill
        style={{
          backgroundImage: `radial-gradient(${LGREEN}55 3px, transparent 3px)`,
          backgroundSize: "60px 60px",
        }}
      />
      <Sequence durationInFrames={90} premountFor={30}>
        <SceneTitle />
      </Sequence>
      <Sequence from={90} durationInFrames={90} premountFor={30}>
        <SceneWhen />
      </Sequence>
      <Sequence from={180} durationInFrames={150} premountFor={30}>
        <SceneWeek1 />
      </Sequence>
      <Sequence from={330} durationInFrames={120} premountFor={30}>
        <SceneQuestion />
      </Sequence>
      {/* 右上の名前 */}
      <div style={{ position: "absolute", top: 110, right: 70, fontSize: 40, fontWeight: 700, color: NAVY, opacity: 0.8 }}>
        理学療法士ruru
      </div>
      {/* 30日の進み具合 */}
      <div style={{ position: "absolute", top: 1620, left: 120, right: 120, height: 18, borderRadius: 9, background: `${NAVY}22` }}>
        <div style={{ width: `${progress * 100}%`, height: "100%", borderRadius: 9, background: GREEN }} />
      </div>
    </AbsoluteFill>
  );
};
