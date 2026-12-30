# AT_agc050_c [AGC050C] Block Game

- 难度：省选/NOI−（difficulty=6）
- 标签：动态规划 DP, 前缀和, 差分
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc050_c

## 题目描述

有一排无限延伸的格子。你和すぬけ君将用这些格子进行如下游戏。

- 裁判会制作一个只包含 `B` 和 `S` 的“回合字符串” $t$，并展示给两人。
- 首先，すぬけ君会站在某一个格子上。
- 然后，对于每个 $i=1,\ldots,|t|$，依次进行以下操作：
  - 如果 $t$ 的第 $i$ 个字符是 `B`，则轮到你操作。你可以选择一个没有其他方块也没有すぬけ君的格子，放置一个方块。放置后，如果すぬけ君的左右两侧格子都被方块占据，则你获胜，游戏结束。
  - 如果 $t$ 的第 $i$ 个字符是 `S`，则轮到すぬけ君操作。すぬけ君可以移动到相邻的空格子，或者选择不动。
- 如果所有回合结束后游戏仍未结束，则すぬけ君获胜，游戏结束。

给定一个只包含 `B`、`S`、`?` 的字符串 $s$。其中 `?` 的数量为 $Q$。每个 `?` 可以独立替换为 `B` 或 `S`，因此一共有 $2^Q$ 种可能的“回合字符串”。在这 $2^Q$ 种情况下，若双方都采取最优策略，你能获胜的方案数是多少？请输出答案对 $998244353$ 取模的结果。

## 输入格式

输入由标准输入给出，格式如下：

> $s$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
BSSBS
```

### 样例输出 #1

```text
0
```

### 样例输入 #2

```text
?S?B????S????????B??????B??S??
```

### 样例输出 #2

```text
16777197
```

## 提示

### 数据范围

- $1 \leq |s| \leq 10^6$
- $s$ 只包含 `B`、`S`、`?`。

### 样例解释 1

第 $1$、$4$ 回合是你的回合，第 $2$、$3$、$5$ 回合是すぬけ君的回合。在这种情况下，双方都采取最优策略时，すぬけ君会获胜。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：AGC050C 题解

- 作者：joke3579（UID 631791）
- 发布时间：2022-11-17 17:52
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/zpwpia4e

## $\text{statement}$

有一个由房间组成的序列，其向左右两端无限延伸。你和 Snuke 在玩下面的游戏：
- 裁判给出一个由 `B` 和 `S` 组成的字符串 $t$，名为回合决定串，并将它展示给两名玩家。
- 首先，Snuke 站在其中一个房间里。
- 随后，对于每个 $i = 1,2,\dots,|t|$，发生如下的事件：
  - 如果 $t$ 中第 $i$ 个字母为 `B`，则这是你的回合。你会选择一个其中没有障碍或 Snuke 的房间，在其中放置一个障碍。这之后，如果 Snuke 所在房间左右两侧的房间均放置有障碍，则你胜利，游戏结束。
  - 如果 $t$ 中第 $i$ 个字母为 `S`，则这是 Snuke 的回合。他可以移动到与当前所在房间相邻且无障碍的房间，或什么都不做。
- 如果 $|t|$ 轮后游戏仍未结束，则 Snuke 胜利，游戏结束。

给定字符串 $s$，其中仅含有 `B`、`S` 与 `?` 三种字符。设 $s$ 中含有 $q$ 个 `?`，有 $2^q$ 种填法将 $s$ 中的 `?` 替换为 `B` 或 `S`，得到一个回合决定串。假设两名玩家都按最优策略操作，在这 $2^q$ 个串中，有多少种填法使得你能胜利呢？

请输出答案模 $998244353$ 的值。

$1\le |s|\le 10^6$。

## $\text{solution}$

记 $(L,R)$ 为 Snuke 可能面对的一个局面，其中 $L$ 为 Snuke 向左可以走入的房间数，$R$ 为 Snuke 向右可以走入的房间数。有 $(L,R)$ 等价于 $(R,L)$。

容易发现你操作的最优策略是将 Snuke 的一侧堵死，令其在这一侧可以走入的房间数为 $0$。重新陈述游戏：   
Snuke 的初始局面为 $(\infty, \infty)$。在 Snuke 的回合，他可以将 $(L,R)$ 的局面转移为 $(L\pm 1, R\mp 1)$ 或不变。在你的回合，你会将 $(L,R)$ 的局面转移为 $(\min\{L,R\},0)$。

可以发现，你进行的每次操作都会至少将 Snuke 的可达范围缩小至原来的二分之一。因此你只需要操作 $O(\log |s|)$ 次就可以胜利。   
这个条件不好计数你胜利的串，但便于计数 Snuke 胜利的串。考虑首先求得在这 $2^q$ 个串中 Snuke 胜利的串的数量，再用 $2^q$ 减去其就是答案。

考虑倒序枚举。我们发现，当位置 $i$ 的字符为 `B` 且其为倒数第 $k$ 个时，必须保证 $i$ 到下一个 `B` 之间存在至少 $2^{k-1}$ 个 `S`。只有这样才能使得 Snuke 在当前情况下不败。   
这引出了 dp 的解法。

由于 dp 方程的第二维取值范围为 $O(\log n)$，总时间复杂度 $O(n\log n)$。

$\text{code : }$

```cpp
#include <bits/stdc++.h>
using namespace std;
#define rep(i,s,t) for (register int i = (s), i##_ = (t) + 1; i < i##_; ++ i)
const int N = 1e6 + 10, mod = 998244353;
int add(int a, int b) { return (a += b) >= mod ? a - mod : a; }
int n, ans = 1, lgv, f[N][24], cnt[N], len;
char s[N];

signed main() {
	ios::sync_with_stdio(false); cin.tie(0), cout.tie(0);
	cin >> s + 1; n = strlen(s + 1), lgv = __lg(n) + 1;
	reverse(s + 1, s + 1 + n);
	rep(i,1,n) {
		if (s[i] == 'B') cnt[i + 1] = cnt[i] + 1;
		else cnt[i + 1] = cnt[i];
		if (s[i] == '?') ans = add(ans, ans);
	} f[0][0] = 1;
	rep(i,1,n) {
		if (s[i] == 'S' or s[i] == '?') {
			memcpy(f[i], f[i - 1], sizeof f[i]);
		}
		if (s[i] == 'B' or s[i] == '?') {
			rep(j,1,lgv) {
				len = 0; if (j > 1) len = 1 << j - 2;
				int from = max(0, i - len - 1); len = min(len, i);
				if (len == 0 or cnt[i] == cnt[i - len]) 
					f[i][j] = add(f[i][j], f[from][j - 1]);
			}
		} 
	} 
  	rep(i,0,lgv) ans = add(ans, mod - f[n][i]);
	cout << ans << '\n';
}
```

---

### 题解 2：题解：AT_agc050_c [AGC050C] Block Game

- 作者：Rain_chr（UID 684254）
- 发布时间：2025-05-22 11:55
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ccmcbwhj

首先不难发现，设 B 的位置分别为 $a_1,a_2,\dots,a_m$，那么 Snuke 可以活动的范围 $x$ 可以枚举 $i=2,3,\dots m$ 计算：

$$x\gets \min(\lceil \frac{x}{2} \rceil,a_i-a_{i-1})$$

最终如果 $x=1$，则玩家胜，否则玩家败。

但是这样极不好做，因为要记录 $x$ 所以复杂度降不下来。

设 $f(x)=\lceil \frac{x}{2} \rceil$，其实 $x$ 可以有另外一种计算方法：

$$x=\min_{i=2}^m f^{(n-i)}(a_i-a_{i-1})$$

考虑之前的递推式中最后一次取 $\min$ 取到 $a_p-a_{p-1}$ 的位置，最终的 $x=f^{(n-p)}(a_p-a_{p-1})$

而在 $p$ 之前的位置和 $p$ 之后的位置计算出来的值一定比 $p$ 计算出来的值大，不然就不满足是最后一次取到 $a_p-a_{p-1}$ 的位置了，所以这样计算是对的。

这样我们就不需要记录 $x$ 了，因为玩家获胜等价于 

$$\exist i,f^{(n-i)}(a_i-a_{i-1})=1$$

不难证明 $f^{(n)}(x)=\lfloor \frac{x-1}{2^{n}}\rfloor+1$，所以条件等价于 

$$\exist i,\lfloor \frac{a_i-a_{i-1}-1}{2^{n-i}}\rfloor=0$$

正难则反，考虑反过来统计 Snuke 赢的方案数再用 $2^q$ 减去这个值，那么 Snuke 赢的条件就是

$$\forall i,\lfloor \frac{a_i-a_{i-1}-1}{2^{n-i}}\rfloor>0$$

显然选择的 $i$ 只有 $O(\log n)$ 个，于是从后往前 DP 记录选择了多少个 B，用前缀和优化转移即可做到 $O(n\log n)$


```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e6+10;
const int mod=998244353;
string s;
int ksm(int a,int b)
{
    int ans=1;
    while(b)
    {
        if(b&1) ans=ans*a%mod;
        a=a*a%mod,b>>=1;
    }
    return ans;
}
int f[30][N],g[30][N];
void add(int &x,int y){x=x+y>=mod?x+y-mod:x+y;}
int get(int id,int l,int r)
{
    if(l>r) return 0;
    return (g[id][l]-g[id][r+1]+mod)%mod;
}
signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    cin>>s,s=' '+s;
    int n=s.size()-1;
    int lst=n,cnt=0;
    bool flag=1;
    for(int i=n;i;i--)
    {
        for(int k=0;k<=20;k++) g[k][i]=g[k][i+1];
        if(s[i]=='S') continue;
        if(flag) f[0][i]=1;
        for(int k=0;k<20;k++) f[k+1][i]=get(k,i+1+(1<<k),lst);
        for(int k=0;k<=20;k++) add(g[k][i],f[k][i]);
        if(s[i]=='B') lst=i,flag=0;
        else cnt++;
    }
    int ans=ksm(2,cnt);
    for(int k=0;k<=20;k++) for(int i=1;i<=lst;i++) add(ans,mod-f[k][i]);
    add(ans,mod-flag);
    cout<<ans;
    return 0;
}
```

---

### 题解 3：题解：AT_agc050_c [AGC050C] Block Game

- 作者：2008verser（UID 373254）
- 发布时间：2024-12-25 14:45
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/3p2352tu

你仔细感受这个游戏，Snuke 有一个活动区间，只要能动他就会向当前区间的中心靠。设两个变量表示他左右边的空位数量。

考虑此时一个 $B$ 对这两个变量的影响，是较大的变量会变为零。

设 $B$ 割开的长度为 $(B),a_1,(B),a_2,(B),\dots,(B),a_m,(B)$，由于游戏性质，不计算最前和最后的段。

$\text{You win}$ 的充要条件是，某次 $B$ 以后 Snuke 另一侧空位是 $0$。

设 $x$ 是某次 $B$ 以后 Snuke 另一侧的空位数，经过一个长为 $a_i$ 以后 $x\leftarrow\min(a_i,\lfloor\frac{x}{2}\rfloor)$。

对每个 $a_i$ 的贡献一起考虑。在把整个序列翻过来情况下，$\text{You win}\Longleftrightarrow\min\left(\lfloor\frac{a_i}{2^{i-1}}\rfloor\right)=0$。

立刻发现当段数超过 $O(\log n)$ 必然是 $\text{You win}$。求出 $\min\left(\lfloor\frac{a_i}{2^{i-1}}\rfloor\right)\gt 0$ 的数量，用总数减去即可。

接下来的 dp 很简单：设 $f_{i,j}$ 填完 $1\sim i$，$i$ 是 $B$，已经有 $j$ 段方案数。

$$
f_{i,j}\to f_{k,j+1},\lfloor\frac{k-i-1}{2^j}\rfloor\gt 0
$$

进行前缀和优化，时间复杂度 $O(n\log n)$。

[AC 链接](https://atcoder.jp/contests/agc050/submissions/61041578)

---

### 题解 4：题解：AT_agc050_c [AGC050C] Block Game

- 作者：ACehomoxue（UID 729457）
- 发布时间：2026-12-11 15:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tge4mdez

注意到我们就是一直在缩短 Snuke 能活动的范围，Snuke 尽量往区间的中间跑，我们每次能见其活动的范围砍半，那么不难发现我们有效的操作次数只有 $\log n$ 次。考虑 dp，设 $dp_{i, j}$ 表示第 $i$ 个位置我们进行了一次操作（即 $i$ 是 `B`），我们还需要最多进行 $j$ 次操作才能赢的方案数，其中 $j$ 至多为 $21$。设 $suf_i$ 表示 $i$ 后面的位置中有多少问号，那么答案就是 $\sum_{i = 1} ^ n dp_{i, 0} 2 ^ {suf_i}$。

设上一个 $s_i$ 为 `B` 的 $i$ 位置为 $lst$。首先对于 dp 的初始状态，当 $lst$ 不存在时且 $s_i$ 不为 `S`，我们能进行第一次操作，有 $dp_{i, 21} = 1$。我们来考虑如何转移。首先，我们设 $g_i$ 表示 Snuke 现在在一个长度为 $i$ 的区间内跑，等他跑到正中间后我们再进行操作，还要多少次才能赢。显然 $g_i$ 就是表示长度为 $i$ 的区间最多需要几次操作才能赢，显然有 $g_1 = 0 \land g_{\lceil \frac i 2 \rceil} + 1$。设 $l_i$ 表示最短需要至多 $i$ 次的区间长度，$r_i$ 表示最长。显然只能在 $S_i$ 不为 `S` 时才能转移，对于 $dp_{i, k}$ 转移有两种，第一种是我们进行操作时，Snuke 还没有跑到正中间，枚举上一次操作的位置 $p$，合法的 $p$ 假如在一个区间 $[s, t]$，不难发现 $s = \max(lst, i - r_k) \land t = i - l_k$，那么有贡献：

$$
\sum_{p \in [s, t]} \sum_{j = k + 1} ^ {21} dp_{p, j}
$$

前缀和优化做到 $O(1)$ 转移。另外一种转移就是等到 Snuke 跑到了区间正中间，枚举上一次操作位置 $p$，$p$ 合法区间应为 $[s, t] \land t = \max(lst, i - r_k) - 1 \land s = lst$，有贡献：

$$
\sum_{p \in [s, t]} dp_{p, k + 1}
$$

前缀和优化做到 $O(1)$ 转移。做完了。

[code](https://atcoder.jp/contests/agc050/submissions/81363506)

---

### 题解 5：AT_agc050_c [AGC050C] Block Game 题解

- 作者：skyskyCCC（UID 541739）
- 发布时间：2023-12-17 21:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qjhubr9r

## 前言。
较远古 AGC 题选做。让你求填法并取模，而且都按最优策略，还要考虑每一个空可以填什么，这个被操作序列还是个无限延伸的，那么显然可以考虑动态规划。
## 分析。
这个动态规划有一种一眼的美感，大体上是很好想的。而且不需要什么大的优化，所以我们直接考虑最暴力的转移方程，我们从最基本的状态开始定义。因为我们考虑的是逃亡方向，所以我们考虑一个状态定义为 $\left(l,r\right)$ 表示 Snuke 的左边有 $l$ 个连续的空位，右侧有 $r$ 个连续的空位。显然遇到第一个 $B$ 之前均是 $\left(+\infty,+\infty\right)$ 而遇见第一个 $B$ 以后，按照最佳策略，我们肯定要在 Snuke 旁边的空位放一个障碍从而使 Snuke 只能有一个固定的逃亡方向，那么此时状态可以退化为 $\left(0,+\infty\right)$。那么我们可以退出规律。设当前状态为 $\left(0,r\right)$ 则经过 $m$ 个 $S$ 和一个 $B$ 后，状态就会退化到 $\left(0,\min\left(m,\dfrac{r}{2}\right)\right)$ 的形式。由此归纳可以得出：若 Snuke 要赢则到倒数第 $i$ 段中 $S$ 的长度至少是 $2^{i-2}\left(i>1\right)$。

此时状态方程就很好设了。设 $dp\left[i\right]\left[j\right]$ 表示第 $i$ 个位置可以为 $B$ 且右侧的 $S$ 为倒数第 $j$ 段，设 $i$ 右边第一个 $B$ 的位置为 $b$ 并且有 $i+2^{j-1}<b$ 存在。这个限制情况是因为 $j\leq\log n$ 存在。从而得出转移方程：
$$dp\left[i\right]\left[j\right]=\sum_{k=i+1}^bdp\left[k\right]\left[j-1\right]$$

一个很明显的前缀和优化动态转移。再考虑第一个 $B$ 所在的位置，设该位置为 $b_2$ 并且 ```?``` 的个数为 $X$ 的话，就有答案的形式：
$$ans=2^X-\sum_{i=1}^{b_2}\sum_{j=1}^{19}dp\left[i\right]\left[j\right]$$

但是有一点需要注意，就是如果你不能操作的情况，这种情况下需要在原基础上减去一。然后稍微处理一下边界情况即可。

代码如下，仅供参考：
```
#include<iostream>
using namespace std;
const int mod=998244353;
string s;
int len,ans=1,l;
int flag=1;
int sum[1000005][50],dp[1000005][50];
int work(int x,int y){
	x+=y;
	return (x<mod)?x:x-mod;
}
int main(){
	cin>>s;
	l=s.length();
	for(int i=s.length()-1;i>=0;i--){
		//cout<<"yep!";
		if(s[i]=='?'){
			ans<<=1;
			if(ans>mod){
				ans-=mod;
			}
		}
		if(s[i]!='S'){
			if(l==s.length()){
				dp[i][0]=1;
			}
			for(int j=0;j<=18;j++){
				if(i+(1<<j)<l){
					dp[i][j+1]=work(sum[i+(1<<j)+1][j],mod-sum[l+1][j]);
				}
			}
		}
		if(s[i]=='B'){
			l=i;
			flag=0;
		}
		for(int j=0;j<=19;j++){
			sum[i][j]=work(dp[i][j],sum[i+1][j]);
		}
	}
	//cout<<"yep!";
	if(flag==1){
		ans--;
	}
	for (int i=0;i<=l;i++){
		for (int j=0;j<=19;j++){
			ans=work(ans,mod-dp[i][j]);
		}
	}
	cout<<ans<<"\n";
	return 0;
}
```
## 后记。
大家如有疑问，可以在评论区提出，我会尽力解答的。

---

