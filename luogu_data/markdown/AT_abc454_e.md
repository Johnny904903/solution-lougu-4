# AT_abc454_e [ABC454E] LRUD Moving

- 难度：提高+/省选−（difficulty=4）
- 标签：二分图, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc454_e

## 题目描述

你会得到正整数 $N, A, B$。保证 $A$ 和 $B$ 都在 $1$ 到 $N$ 之间（包括端点）。

有一个 $N\times N$ 的网格。第 $i$ 行第 $j$ 列的格子记作 $(i,j)$。初始时，有一个棋子放在格子 $(1,1)$ 处。

你需要经过 $N^2-2$ 步（每步走到一个相邻格子——上下左右均可），把棋子最终移动到 $(N,N)$，且需要经过网格上的每一个格子，除了 $(A,B)$，且在移动过程中，不能经过同一个格子超过一次（即除了起点 $(1,1)$ 和终点 $(N,N)$，在中途均不能重复到达，起点和终点在路径中也只能被经过一次）。

判断是否存在一条满足条件的路径。如果存在，输出一条方案。

有 $T$ 组数据，请依次解决。

## 输入格式

输入通过标准输入给出，格式如下：

> $T$  
> $\text{case}_1$  
> $\text{case}_2$  
> $\vdots$  
> $\text{case}_T$

每组数据一行，格式如下：

> $N \quad A \quad B$

## 输出格式

请按照题目顺序输出每组数据的答案，每组答案之间用换行分隔。

对于每组数据：

- 如果不存在满足要求的路径，输出 `No`。
- 如果存在，输出如下格式：

> Yes $S_1S_2\ldots S_{N^2-2}$

其中 $S_k$ 表示第 $k$ 步的方向，假设第 $k$ 步前棋子在 $(i,j)$：

- $S_k=$ `L` 表示从 $(i,j)$ 走到 $(i,j-1)$；
- $S_k=$ `R` 表示从 $(i,j)$ 走到 $(i,j+1)$；
- $S_k=$ `U` 表示从 $(i,j)$ 走到 $(i-1,j)$；
- $S_k=$ `D` 表示从 $(i,j)$ 走到 $(i+1,j)$。

如果有多组满足要求的路径，输出任意一组即可。

## 样例

### 样例输入 #1

```text
3
2 1 2
3 2 2
4 3 2
```

### 样例输出 #1

```text
Yes
DR
No
Yes
RRRDLLLDDRRURD
```

## 提示

### 样例解释 1

考虑第一组数据。

起点在 $(1,1)$，可以按如下方式走两步：

- 首先向下移动，棋子到 $(2,1)$；
- 然后向右移动，棋子到 $(2,2)$。

该方案满足题目的要求。

### 约束条件

- $1\leq T \leq 5000$
- $2 \leq N \leq 10^3$
- $1 \leq A, B \leq N$
- $(A,B) \neq (1,1),(N,N)$
- 所有组数据的 $N^2$ 之和不超过 $10^6$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc454_e [ABC454E] LRUD Moving

- 作者：xubaichuan（UID 1331997）
- 发布时间：2026-04-19 19:08
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/sidtczx1

@Little_Crocodile 太强了，orzorzorz。

---

首先黑白染色，如果 $(i+j) \bmod 2 = 0$ 把 $(i, j)$ 染成黑色，否则染成白色。显然，$(1, 1)$ 和 $(n, n)$ 都是黑色的，一条 $(1, 1)$ 到 $(n, n)$ 的路径形如：黑格 -> 白格 -> 黑格 -> ... -> 白格 -> 黑格。

下面对 $n$ 和 $(a, b)$ 分类讨论：

* $n \bmod 2 = 1$
  * $(a+b) \bmod 2 = 0$，要走 $\frac {n^2-1} 2$ 个黑格、$\frac {n^2-1} 2$ 个白格，不存在这样的路径。
  * $(a+b) \bmod 2 = 1$，要走 $\frac {n^2+1} 2$ 个黑格、$\frac {n^2-3} 2$ 个白格，也无解。
* $n \bmod 2 = 0$
  * $(a+b) \bmod 2 = 0$，要走 $n^2-1$ 个黑格、$n^2$ 个白格，同样无解。
  * $(a+b) \bmod 2 = 1$，要走 $n^2$ 个黑格、$n^2-1$ 个白格，可能有解。

综上：$n \bmod 2 = 1$ 或 $(a+b) \bmod 2 = 0$ 时一定无解。

事实上，当 $n \bmod 2 = 0$ 且 $(a+b) \bmod 2 = 1$ 时一定有解。

假设 $a \bmod 2 = 1$，如果不满足则以主对角线为轴翻转网格并交换 $a, b$，我们可以这样构造路径（黑色圆形表示 $(a, b)$）：

![](https://cdn.luogu.com.cn/upload/image_hosting/gt33hycw.png)

这里给出一种比较清晰的实现：

```cpp
#include <bits/stdc++.h>

using namespace std;

int T, n, a, b;

int main() {
    cin >> T;
    while (T--) {
        cin >> n >> a >> b;
        if (n % 2 == 1 || (a + b) % 2 == 0) {
            cout << "No\n";
            continue;
        } 

		bool f = a % 2 == 1;
        if (!f) {
            swap(a, b);
        }

        #define lt j--, ans += f ? 'L' : 'U'
        #define rt j++, ans += f ? 'R' : 'D'
        #define up i--, ans += f ? 'U' : 'L'
        #define dn i++, ans += f ? 'D' : 'R'

        int i = 1, j = 1;
        string ans;
        for (; i < a; dn) {
            if (i % 2 == 1) {
                for (; j < n; rt);
            } else {
                for (; j > 1; lt);
            }
        }
        dn, rt;
        for (; j < b; up, rt, dn, rt);
        for (; j < n; rt, up, rt, dn);
        for (dn; i <= n; dn) {
            if (i % 2 == 1) {
                for (; j > 1; lt);
            } else {
                for (; j < n; rt);
            }
        }

        ans.pop_back();
        cout << "Yes\n" << ans << '\n';
    }
    return 0;
}
```

---

### 题解 2：题解：AT_abc454_e [ABC454E] LRUD Moving

- 作者：I_Love_DS（UID 1118614）
- 发布时间：2026-04-19 10:07
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/wibih832

建议评绿。

## 思路

首先黑白染色后可以发现，每次移动就是从黑点到白点，或者从白点到黑点。因为起点和终点都是白点，所以要经过所有点，要保证黑点数比白点数少一个。也就是，$n$ 为偶数且 $x+y$ 为奇数时，才有可能达到要求。

下面给一种构造性证明这种情况一定能达到要求：

- 将格子两列一组分组。
- 障碍格子不在的组，竖向蛇形排列。
- 在障碍格子所在的组，横向蛇形排列。

例如，$n=6,x=3,y=4$ 时，可以这么构造：

![](https://cdn.luogu.com.cn/upload/image_hosting/t97jvpl4.png)

## 代码

```cpp
#include <bits/stdc++.h>
#define ll long long
#define pii pair <int, int>
#define pll pair <ll, ll>
#define fi first
#define se second
#define y1 noip200
#define stp(x) fixed << setprecision(x)

using namespace std;

const int N = 5e5 + 50, p = 1e9 + 7, inf = 1 << 29;

int n, x, y;

void init() {

}

void solve() {
	cin >> n >> x >> y;
	if (n % 2 == 1 || (x + y) % 2 == 0) {
		cout << "No\n";
		return;
	}
	cout << "Yes\n";
	int a = 1, b = 1;
	for (int i = 1; i < (y + 1) / 2; i++) {
		for (int j = 1; j < n; j++) cout << "D", a++;
		cout << "R", b++;
		for (int j = 1; j < n; j++) cout << "U", a--;
		cout << "R", b++;
	}
	bool ok = 0;
	for (int i = 1; i < n; i++) {
		if (i & 1) {
			if ((a == x && b + 1 == y) || ok) cout << "DR", ok = 1;
			else cout << "RD";
			a++, b++;
		} else {
			if ((a == x && b - 1 == y) || ok) cout << "DL", ok = 1;
			else cout << "LD";
			a++, b--;
		}
	}
	for (int i = 1; i <= n / 2 - (y + 1) / 2; i++) {
		cout << "R", b++;
		for (int j = 1; j < n; j++) cout << "U", a--;
		cout << "R", b++;
		for (int j = 1; j < n; j++) cout << "D", a++;
	}
	cout << endl;
}

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	init();
	int t = 1;
	cin >> t;
	while (t--) solve();
	return 0;
}

```

---

### 题解 3：题解：AT_abc454_e [ABC454E] LRUD Moving

- 作者：Timmylyx（UID 750943）
- 发布时间：2026-04-19 13:30
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/3td1rvnl

前排提示：图片建议放大观看。

一个神秘的构造题目。

首先使用常见的小学奥数黑白相间染色法，将网格按照 $(i+j)$ 的奇偶性染色，如图。

![黑白染色](https://cdn.luogu.com.cn/upload/image_hosting/fnekzmte.png)

对于任意路线，我们发现都是从黑点开始，到黑点结束，黑白相间的路线，此时需满足黑点数量为白点加一，如图。

![任意路径](https://cdn.luogu.com.cn/upload/image_hosting/r4emgv3e.png)


如果 $n$ 为奇数，则初始黑点比白点多一个，否则黑白相同（上图给出的是 $n$ 为偶数）

如果 $n$ 为奇数，无论去掉什么颜色的点都不太行。

如果 $n$ 为偶数，则可以去掉一个白点使得路径存在。

接下来考虑我们的构造，我们给出一个合法的路径的样子，如图。

![合法答案路径](https://cdn.luogu.com.cn/upload/image_hosting/ypby84t0.png)。

发现答案分为五段，蓝、棕、黄、紫、红。

蓝：不断左右摇摆，填满上面的一部分。

棕：不断上下摇摆，填满左下角的一部分。

黄：不断上下摇摆，填满右下角的一部分，**留出一条通道。**

紫：不断上下摇摆，填满中间偏右的两行。

红：不停向下，通过黄留出的通道抵达终点。

我们发现，这样只要被选择的绿点在偶数行奇数列就 ok。

如果不在，那么我们可以旋转获得答案，如图。

![旋转起来](https://cdn.luogu.com.cn/upload/image_hosting/76bygwu1.png)

这里有一个特殊情况：**绿点在边界上**。

这里我们发现我们不可以留出通道了，所以要特殊构造一下，如图。

![特殊情况真烦人](https://cdn.luogu.com.cn/upload/image_hosting/65ufn9n9.png)

这里我们的绿就是前面黄、紫、红的合成部分。

代码的话，我们的细节很多（我调到距离比赛结束三十秒才通过）

我们把代码拆成几个部分。

### Part1 xiaohang（消行）

适用：蓝色部分，绿色部分。

功能：尽可能的朝左右两边移动，移动不了就朝下面走一步。

```cpp
void xiaohang(){
	while (y!=n&&!vis[x][y+1]){
		y++; vis[x][y]=1; ans+="R"; 
	}
	while (y!=1&&!vis[x][y-1]){
		y--; vis[x][y]=1; ans+="L";
	}
	x++; vis[x][y]=1; ans+="D";
} 
```

### Part2 xiaolie（消列）

适用：棕色部分、紫色部分、红色部分。

功能：尽可能朝上下移动，移动不了的朝右走一格。

```cpp
void xiaolie(){
	while (x!=1&&!vis[x-1][y]){
		x--; vis[x][y]=1; ans+="U";
	}
	while (x!=n&&!vis[x+1][y]){
		x++; vis[x][y]=1; ans+="D"; 
	}
	y++; vis[x][y]=1; ans+="R";
}
```

### Part3 xiaohang_rev （反向消行）

适用：黄色部分。

功能：尽可能的朝左右两边移动，移动不了就朝上面走一步。

```cpp
void xiaohang_rev(){
	while (y!=n&&!vis[x][y+1]){
		y++; vis[x][y]=1; ans+="R"; 
	}
	while (y!=1&&!vis[x][y-1]){
		y--; vis[x][y]=1; ans+="L";
	}
	x--; vis[x][y]=1; ans+="U";
} 
```

### Part4 输入、清空、特判与翻转

功能：输入数据、清空标记、判断是否合法并且考虑翻转。

```cpp
	while (t--){
		cin>>n>>a>>b; ans=""; int tmp=0;
		if (n%2==1||(a%2==b%2)){
			cout<<"No\n";
			continue;
		}
		cout<<"Yes\n";
		if (a%2==0) swap(a,b),tmp=1;
		for (int i=1; i<=n; i++)for (int j=1; j<=n; j++) vis[i][j]=0;
		x=1; y=1; vis[x][y]=1;
		vis[a][b]=1;
```

### Part 5 蓝色与棕色

功能：消除上面和左下角的部分，注意边界情况。

```cpp
		for (int i=1; i<a; i++) xiaohang();
		for (int i=1; i<(b==n?b-1:b); i++) xiaolie();
```

### Part 6 两种情况

功能：处理紫、红、黄（或绿色）部分。

循环上限大家自己计算，很简单。

```cpp
		if (b!=n){
			for (int i=a; i<=n; i++) vis[i][n]=1;//留出通道
			for (int i=1; i<=n-a-1; i++) xiaohang_rev();
			for (int i=a; i<=n; i++) vis[i][n]=0;
			for (int i=1; i<=n-b+1; i++) xiaolie();
		}
		else{
			for (int i=1; i<=n-a+1; i++) xiaohang();
		}
```

### Part 7 输出

功能：输出、处理翻转后的答案。

```cpp
		string ANS=ans.substr(0,ans.size()-1);//注意这里的最后一步会走出棋盘
		for (auto x:ANS){
			if (!tmp) cout<<x;
			else{
				if (x=='R'||x=='D') x='R'+'D'-x;
				if (x=='L'||x=='U') x='L'+'U'-x;
				cout<<x;
			} 
		}
		cout<<"\n";
```

### Part 8 完整代码

:::info[完整代码]

```cpp
#include <bits/stdc++.h>
using namespace std;
int x,y,n,a,b;
bool vis[1010][1010];
string ans;
void xiaohang(){
	while (y!=n&&!vis[x][y+1]){
		y++; vis[x][y]=1; ans+="R"; 
	}
	while (y!=1&&!vis[x][y-1]){
		y--; vis[x][y]=1; ans+="L";
	}
	x++; vis[x][y]=1; ans+="D";
} 
void xiaolie(){
	while (x!=1&&!vis[x-1][y]){
		x--; vis[x][y]=1; ans+="U";
	}
	while (x!=n&&!vis[x+1][y]){
		x++; vis[x][y]=1; ans+="D"; 
	}
	y++; vis[x][y]=1; ans+="R";
}
void xiaohang_rev(){
	while (y!=n&&!vis[x][y+1]){
		y++; vis[x][y]=1; ans+="R"; 
	}
	while (y!=1&&!vis[x][y-1]){
		y--; vis[x][y]=1; ans+="L";
	}
	x--; vis[x][y]=1; ans+="U";
} 
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	int t; cin>>t;
	while (t--){
		cin>>n>>a>>b; ans=""; int tmp=0;
		if (n%2==1||(a%2==b%2)){
			cout<<"No\n";
			continue;
		}
		cout<<"Yes\n";
		if (a%2==0) swap(a,b),tmp=1;
		for (int i=1; i<=n; i++)for (int j=1; j<=n; j++) vis[i][j]=0;
		x=1; y=1; vis[x][y]=1;
		vis[a][b]=1;
		for (int i=1; i<a; i++) xiaohang();
		for (int i=1; i<(b==n?b-1:b); i++) xiaolie();
		
		if (b!=n){
			for (int i=a; i<=n; i++) vis[i][n]=1;
			for (int i=1; i<=n-a-1; i++) xiaohang_rev();
			for (int i=a; i<=n; i++) vis[i][n]=0;
			for (int i=1; i<=n-b+1; i++) xiaolie();
		}
		else{
			for (int i=1; i<=n-a+1; i++) xiaohang();
		}
		string ANS=ans.substr(0,ans.size()-1);
		for (auto x:ANS){
			if (!tmp) cout<<x;
			else{
				if (x=='R'||x=='D') x='R'+'D'-x;
				if (x=='L'||x=='U') x='L'+'U'-x;
				cout<<x;
			} 
		}
		cout<<"\n";
	}
} 
```

:::

祝大家期中 rp++。

---

### 题解 4：题解：AT_abc454_e [ABC454E] LRUD Moving

- 作者：stripe_python（UID 928879）
- 发布时间：2026-04-19 11:34
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/sku2qi77

赛时归纳构造做法。

> 现有一个 $n \times n$ 的网格。你需要从 $(1,1)$ 开始游走，不重不漏地经过除 $(x,y)$ 以外的格子恰好一次，到达 $(n,n)$。输出构造或报告无解。
>
> 多测，$\sum n^2 \le 10^6$，2 秒，1024 MB。

先考虑怎么判无解。

将网格黑白染色，若 $(x_i+y_i) \bmod 2=0$ 染成黑色，否则染成白色。那么起终点都是黑色，且每次移动切换颜色，故合法路径中，黑色格子必须恰好比白色格子多 $1$ 个。

于是有解的第一个必要条件是 $(n^2 -1) \bmod 2=1 \iff n \bmod 2=0$。

下面默认 $n$ 为偶数，则黑白格都有 $\frac{n^2}{2}$ 个。路径恰好需要走过 $\frac{n^2}{2}$ 个黑格和 $\frac{n^2}{2}-1$ 个白格，因此 $(x,y)$ 必然为白格，也即 $(x+y) \bmod 2=1$ 是有解的第二个必要条件。

判掉两个无解条件后断言有解，下面给出构造式证明。

注意到下面这种走法：

![](https://cdn.luogu.com.cn/upload/image_hosting/1q1fswxz.png)

通过走一个折线，可以删去上面两行，从而把问题规约为 $(n-2) \times n$ 的子问题。那么同理也可以删去左边两列。

考虑禁入点如果在绿区就炸了。但是仔细思考一下，操作是可逆的，我们也可以视为删去右边两列 / 下面两行，只是操作序列的添加顺序不同。

这样就可以归纳构造了。每次分治下去，一定有一种删行列的方案是合法的，最终 $2 \times 2$ 的情形特判。黑白染色后 $2 \times 2$ 一定有解。

复杂度 $O(n^2)$。

:::::info[代码]
```cpp line-numbers
const int N = 1e6 + 5;
int n, x, y;
string s;

bool check(int x1, int x2, int y1, int y2) {
    return x1 <= x && x <= x2 && y1 <= y && y <= y2;
}
void solve(int x1, int x2, int y1, int y2) {
    if (x2 - x1 == 1 && y2 - y1 == 1) {
        if (x == x1 && y == y2) s += "DR";
        else s += "RD";
        return;
    }
    if (x1 + 1 < x2 - 1 && !check(x1, x1 + 1, y1, y2)) {
        s += string(y2 - y1, 'R') + 'D' + string(y2 - y1, 'L') + 'D';
        solve(x1 + 2, x2, y1, y2);
    } else if (x1 + 1 < x2 - 1 && !check(x2 - 1, x2, y1, y2)) {
        solve(x1, x2 - 2, y1, y2);
        s += 'D' + string(y2 - y1, 'L') + 'D' + string(y2 - y1, 'R');
    } else if (y1 + 1 < y2 - 1 && !check(x1, x2, y1, y1 + 1)) {
        s += string(x2 - x1, 'D') + 'R' + string(x2 - x1, 'U') + 'R';
        solve(x1, x2, y1 + 2, y2);
    } else {
        solve(x1, x2, y1, y2 - 2);
        s += 'R' + string(x2 - x1, 'U') + 'R' + string(x2 - x1, 'D');
    }
}

void _main() {
    cin >> n >> x >> y;
    if (n & 1) return cout << "No\n", void();
    if ((x + y) % 2 == 0) return cout << "No\n", void();
    cout << "Yes\n"; 
    s.clear(), solve(1, n, 1, n);
    cout << s << '\n';
} 
```
:::::

赛时一眼秒了 [F](https://www.luogu.com.cn/article/1nucklmx)，然后 E 做了[一万年](https://atcoder.jp/contests/abc454/submissions/75081496)，结果把 G 读成了换根，然后痛失 AK /ll

---

### 题解 5：题解：AT_abc454_e [ABC454E] LRUD Moving

- 作者：jiangyunuo（UID 1061050）
- 发布时间：2026-04-19 10:44
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/dc9q48cb

### 前言：
[一条关于 E 的帖子](https://www.luogu.com.cn/discuss/1279911)。

### 大体思路：
看到这个题目是不是感觉很熟悉，网上常常有一些这样的挑战，比如这样的：

![就像这样](https://cdn.luogu.com.cn/upload/image_hosting/r8mznfnh.png)

显然，图中的情况是不行的，我们可以利用染色法来判断，染色方法便是 $(1,1)$ 为黑格，$(1,2)$ 为白格，$(2,1)$ 为白，$(1,3)$ 为黑，以此类推，保证白格周围四个都是黑格，黑格周围四个都是白格。同时我们可以推出，如果 $(x,y)$ 中，$x+y$ 是偶数，那么这个格子是黑格，反之是白格，所以起点 $(1,1)$ 和终点 $(n,n)$ 都是黑格。很明显，黑格只能走到白格，白格也只能走到黑格，所以我们的路径上，黑格数量必须比白格的数量多一个。

由此我们可以求出哪些是可以的，我们不难发现，其实只有 $n$ 为偶数且 $(a,b)$（下称红格）实际为白格才是可以的。这里证明不难，可以通过上一段分类讨论推出来，所以不多赘述。

接着就考虑路径了，我们以两行为一组，分四种情况讨论：

1. 如果这两行不包含红格且红格在下面，那么我们可以从左走到右，再向下，从右走到左，向下进入下一组。
2. 如果这两行中的第一行包含了红格，则竖着蛇形走位，显然红格是在奇数行，同时实际是白格，所以红格在第偶数个格，所以蛇形走位时按照下右上右的做法，反复操作可以来到红格前，接着下右，即可来到红格下方，此时，又可以循环右上右下了，最终会到第二行的最后一格，如果不是终点，就可以向下走了。
3. 如果这两行中的第二行包含了红格，那也竖着蛇形走位，显然红格是在偶数行，同时实际是白格，所以红格在第奇数个格，也可以蛇形走位时按照下右上右的做法，反复操作可以来到红格上，接着右下，即可来到红格右方，此时，又可以循环右上右下了，最终会到第二行的最后一格，如果不是终点，就可以向下走了。
4. 如果这两行不包含红格且红格在上面，那么就与一相反，因为经过红格那一组后，从左边进入下一行就变成从右边进入下一行。此时走到最左边，向下，再向右走，如果是终点，就可以结束了，反之，继续向下。

### 代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
int t,n,a,b,c,d;
bool z;
int main(){
	cin>>t;
	while(t--){
		cin>>n>>a>>b;
		c=(n*n+1)/2;
		d=n*n-c;
		if((a+b)%2==0)c--;
		else d--;
		z=0;
		if(c==d+1){
			cout<<"Yes"<<endl;
			for(int i=1;i<=n-1;i+=2){
				if(a!=i&&a!=i+1){
					if(!z){
						for(int j=2;j<=n;j++){
							cout<<"R";
						}
						cout<<"D";
						for(int j=n;j>1;j--){
							cout<<"L";
						}
						if(i!=n-1)cout<<"D";
					}
					else{
						for(int i=n;i>1;i--){
							cout<<"L";
						}
						cout<<"D";
						for(int i=2;i<=n;i++){
							cout<<"R";
						}
						if(i!=n-1)cout<<"D";
					}
				}
				else{
					if(a==i){
						for(int j=1;j<b-2;j+=2){
							cout<<"DRUR";
						}
						cout<<"DR";
						for(int j=b+1;j<n;j+=2){
							cout<<"RURD";
						}
						if(i!=n-1)cout<<"D";
					}
					else{
						for(int j=1;j<=b-2;j+=2){
							cout<<"DRUR";
						}
						cout<<"RD";
						for(int j=b+2;j<n;j+=2){
							cout<<"RURD";
						}
						if(i!=n-1)cout<<"D";
					}
					z=1;
				}
			}
			cout<<endl;
		}
		else cout<<"No"<<endl;
	}
	return 0;
}
/*
101010
010101
101010
010101
101010
010101
*/
```

第一次比赛中完成 E，所以写一篇题解庆祝下，感谢管理审核。

---

### 题解 6：AT_abc454_e [ABC454E] LRUD Moving 题解

- 作者：zhouzihang1（UID 827018）
- 发布时间：2026-04-19 20:31
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/tk659pgi

没打，赛后做的。

### 判无解

手动打表（$n \le 6$）发现 $n$ 是奇数或 $a+b$ 是偶数无解。

证明考虑将网格图黑白染色令 $\forall a,b$，$a+b$ 是偶数的 $(a,b)$ 为黑色，其余为白色。发现从 $(1,1)$ 走到 $(n,n)$ 的序列是收尾为黑，其余交替黑白的序列。

- $n$ 是奇数时，$n^2-1$ 是偶数，不能满足上述条件。
- $a+b$ 是偶数时，黑色网格数量少于白色网格数量，不能满足上述条件。

### 构造

下文默认 $a$ 是偶数，$b$ 是奇数，对于 $a$ 是奇数的情况只需交换 $a,b$ 即可。

先构造包含 $(1,1)$ 和 $(a,b)$ 的矩形，发现可以先通过如下方式不断接近 $(a,b)$。

![](https://cdn.luogu.com.cn/upload/image_hosting/kx7ejwqv.png)

即先向右走一段距离，再往回走。

当我们距离 $(a,b)$ 足够近的时候，可以用如下走法：

![](https://cdn.luogu.com.cn/upload/image_hosting/sqvc6eh0.png)

这样我们就填满了顶点为 $(1,1)$ 和 $(a,b+1)$ 的矩形，接下来就分下面和右面两部分分别构造即可。

[submission](https://atcoder.jp/contests/abc454/submissions/75112913)

---

### 题解 7：AT_abc454_e [ABC454E] LRUD Moving 题解

- 作者：zrl123456（UID 1115784）
- 发布时间：2026-04-18 23:16
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/k0hp5yr4

:::::info[闲话]
小学奥数板子题，但是没见过，哈哈。
:::::
:::::success[Hint 1]
在四联通网格上不重不漏地走完几乎所有格，考虑小学奥数经典 trick。
:::::
:::::success[Hint 2]
应用此 trick 后考虑我们能得出哪些 $(n,a,b)$ 必定不合法。
:::::
:::::success[Hint 3]
考虑对于剩余的情况给出一种构造。尝试递归构造。
:::::
#### 对应 Hint 1：
考虑何时 $(n,a,b)$ 会有解，（小学奥数）经典地，我们令所有 $i+j$ 为偶数的 $(i,j)$ 格子为白色，$i+j$ 为奇数的为黑色。这样一开始我们位于白色格子上，并且每移动一步都会所在格子都会改变颜色，考虑我们现在能得出什么信息。  
#### 对应 Hint 2：
我们发现 $(1,1)$ 格和 $(n,n)$ 格必定为白色，那么我们肯定是以白色、黑色、白色、黑色、……、白色、黑色、白色的方式行走的，那么我们能得出下面两条规律：
- 走过的格数一定是奇数。
- 白色个数一定比黑色个数多 $1$。

相应地，我们能用 $n,a,b$ 表示上面的条件：
- 一共走了 $n^2-1$ 格，也就是 $n^2-1$ 是奇数，即 $n$ 是偶数。
- $n$ 是偶数时容易发现整个棋盘上黑白色数量是相同的（每一行都是相同的），那么扣除的那一个格子必须是黑色，即 $a+b$ 为奇数。
#### 对应 Hint 3：
现在我们无法直接推出任何信息了，考虑给出构造。同时我们也考虑到直接给出构造可能细节特别多，所以我们考虑递归地给出构造。  

考虑当前需要构造的状态为 $(n,m,a,b)$（$n$ 行 $m$ 列，$a,b$ 意义同上），考虑从外往内剥掉网格：
- 如果 $a\ge 3$，那么最上面的两行可以剥去，具体地，向右走到底、向下走一格、向左走到底、向下走一格、递归子问题 $(n-2,m,a-2,b)$。
- 如果 $a\le n-2$，那么最下面的两行可以剥去，具体地，递归子问题 $(n-2,m,a,b)$、向下走一格、向左走到底、向下走一格、向右走到底。
- 如果 $b\ge 3$ 或 $b\le m-2$ 是同理的，请读者自行推导，略去。
- 那么现在唯一的一种情况就是 $n=m=2$，此时 $a=1,b=2$ 或 $a=2,b=1$，容易发现均有解。

这样我们就对剩下的每一种情况给出了构造。  
时间复杂度为 $\Theta(n^2)$，空间复杂度为 $\Theta(1)$。  

[code](https://atcoder.jp/contests/abc454/submissions/75093107)

---

### 题解 8：题解：AT_abc454_e [ABC454E] LRUD Moving

- 作者：good1210（UID 1497153）
- 发布时间：2026-04-19 10:49
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/m0yxnj64

## 分析

将网格按照此方式染色：对于一个格子 $(u,v)$，若 $u+v$ 为偶，则为黑色，否则为白色（$u+v$ 为奇时）。

我们考虑哪些情况下是**无解**的。

首先，从 $(1,1)$ 至 $(n,n)$ 且不经过 $(a,b)$ 的路径上经过了 $n^2-1$ 个格子。记 $\text{B}$ 为黑，$\text{W}$ 为白，可知格子颜色序列形如 $\text{B},\text{W},\text{B},\text{W},\cdots,\text{B},\text{W},\text{B}$。若路径长度为偶，则最后一个格子应为白，矛盾，于是 $n$ 为奇时一定无解。

接着，考虑 $n$ 为偶时 $(a,b)$ 的颜色，若其为黑色，则根据上文的分析，路径会经过 $\dfrac{n^2}{2}$ 个黑格子和 $\dfrac{n^2-2}{2}$ 个白格子，此时若将黑格子 $(a,b)$ 纳入，则有 $\dfrac{n^2+2}{2}$ 个黑格子和 $\dfrac{n^2-2}{2}$ 白格子，显然这是不成立的，于是当 $(a,b)$ 为黑格子时（即 $a+b$ 为偶时）无解。

:::info[$n\times n$ 网格黑白格子数量（$n$ 为偶）]
可知每行都有 $\dfrac{n}{2}$ 个黑格子和 $\dfrac{n}{2}$ 个白格子。

共 $n$ 行，于是黑格子应有 $\dfrac{n^2}{2}$ 个，白格子也有 $\dfrac{n^2}{2}$ 个。
:::

剩下的情况即是 $n$ 为偶且 $a+b$ 为奇的情况，这种情况满足上述的两个约束，是一定有解的。

## 构造

在 $n$ 为偶且 $a+b$ 为奇的情况下，要求构造出一个移动方式，步数为 $n^2-2$。

我们要走遍整个网格，先考虑小情况 $n=2$：

- 若 $a=1,b=2$，则移动方式为 $\texttt{DR}$。

- 若 $a=2,b=1$，则移动方式为 $\texttt{RD}$。

接着我们考虑是否能从较大的情况归为 $n=2$ 下的小情况。我们考虑删除一些空行和列，在此过程中可能会使正方形网格变成长方形网格。

首先记 $\left\langle n,m,a,b \right\rangle$ 为：$n$ 行 $m$ 列的网格下不能经过 $(a,b)$ 的问题（具体意义见原题面），且**保证有解**。

- 若 $(a,b)$ 上面还有两个空行（即 $a>2$），则我们可构造方式 $\underset{\textsf{共 }m-1\textsf{ 个 }\texttt{R}}{\underbrace{\texttt{RR}\dots\texttt{R}}}\texttt{D}\underset{\textsf{共 }m-1\textsf{ 个 }\texttt{L}}{\underbrace{\texttt{LL}\dots\texttt{L}}}\texttt{D}$，使得我们从 $\left\langle n,m,a,b \right\rangle$ 的问题化为了 $\left\langle n-2,m,a-2,b \right\rangle$ 的问题。

- 若 $(a,b)$ 下有两个空行（即 $a<n-1$），则我们也可构造相同的方式 $\underset{\textsf{共 }m-1\textsf{ 个 }\texttt{R}}{\underbrace{\texttt{RR}\dots\texttt{R}}}\texttt{D}\underset{\textsf{共 }m-1\textsf{ 个 }\texttt{L}}{\underbrace{\texttt{LL}\dots\texttt{L}}}\texttt{D}$，使得我们从 $\left\langle n,m,a,b \right\rangle$ 的问题化为了 $\left\langle n-2,m,a,b \right\rangle$ 的问题。

重复上述的删除，直到 $n=2$ 为止。

对于列，同理可得：

- 若 $(a,b)$ 左侧有两个空列（即 $b>2$），则我们可构造方式 $\underset{\textsf{共 }n-1\textsf{ 个 }\texttt{D}}{\underbrace{\texttt{DD}\dots\texttt{D}}}\texttt{R}\underset{\textsf{共 }n-1\textsf{ 个 }\texttt{U}}{\underbrace{\texttt{UU}\dots\texttt{U}}}\texttt{R}$，使得我们从 $\left\langle n,m,a,b \right\rangle$ 的问题化为了 $\left\langle n,m-2,a,b-2 \right\rangle$ 的问题。

- 若 $(a,b)$ 右侧有两个空列（即 $b<m-1$），则我们还可构造方式 $\underset{\textsf{共 }n-1\textsf{ 个 }\texttt{D}}{\underbrace{\texttt{DD}\dots\texttt{D}}}\texttt{R}\underset{\textsf{共 }n-1\textsf{ 个 }\texttt{U}}{\underbrace{\texttt{UU}\dots\texttt{U}}}\texttt{R}$，使得我们从 $\left\langle n,m,a,b \right\rangle$ 的问题化为了 $\left\langle n,m-2,a,b \right\rangle$ 的问题。

重复上述的删除，直到 $m=2$ 为止。

当 $n=2,m=2$ 时，我们就可以使用上述的小情况快速求出结果。

单次的时间复杂度为 $O(n^2)$，是比较优秀的。

## 代码

实现上，我使用了循环的写法，记录两个字符串为前缀 $\text{pre}$ 和后缀 $\text{suf}$，同时 $n=2,m=2$ 后需要反转一下记录的后缀 $\text{suf}$。

```cpp
#include <iostream>
#include <algorithm>
#include <bitset>
#include <stack>
#include <queue>
#include <vector>
#include <map>
#include <unordered_map>
#include <set>
#include <unordered_set>
#include <cmath>
#include <cstdlib>
#include <string>
#include <cstring>
#include <iomanip>

#define int long long
#define fi first
#define se second

using namespace std;

int T;
int dx[] = {-1, 0, 0, 1};
int dy[] = {0, -1, 1, 0};
string dc = "ULRD";
bool vis[1005][1005];

// n 行 m 列不能经过 (a,b) 的问题
inline sting solve(int n, int m, int a, int b) {
    string res, pre = "", suf = "";
    while (n > 2) {
        if (a > 2) {
            for (int i = 1; i <= m - 1; i++) pre.push_back('R');
            pre.push_back('D');
            for (int i = 1; i <= m - 1; i++) pre.push_back('L');
            pre.push_back('D');
            n -= 2;
            a -= 2;
        }
        if (a < n - 1) {
            for (int i = 1; i <= m - 1; i++) suf.push_back('R');
            suf.push_back('D');
            for (int i = 1; i <= m - 1; i++) suf.push_back('L');
            suf.push_back('D');
            n -= 2;
        }
    }
    while (m > 2) {
        if (b > 2) {
            for (int i = 1; i <= n - 1; i++) pre.push_back('D');
            pre.push_back('R');
            for (int i = 1; i <= n - 1; i++) pre.push_back('U');
            pre.push_back('R');
            m -= 2;
            b -= 2;
        }
        if (b < m - 1) {
            for (int i = 1; i <= n - 1; i++) suf.push_back('D');
            suf.push_back('R');
            for (int i = 1; i <= n - 1; i++) suf.push_back('U');
            suf.push_back('R');
            m -= 2;
        }
    }
    reverse(suf.begin(), suf.end()); // 注意还要反转
    if (a == 1 && b == 2) res = pre + "DR" + suf;
    else res = pre + "RD" + suf;
    return res;
}

signed main() {
    cin >> T;
    while (T--) {
        int n, a, b;
        cin >> n >> a >> b;
        if (n % 2 == 1) { cout << "No\n"; continue; }
        if ((a + b) % 2 == 0) { cout << "No\n"; continue; }
        cout << "Yes\n";
        cout << solve(n, n, a, b) << "\n";
    }
    return 0;
}
```

总时间复杂度为 $O(\sum n^2)$ 的，可以通过本题（题上说了 $\sum n^2\le 10^6$，这也算是一种提示）。

---

### 题解 9：题解：AT_abc454_e [ABC454E] LRUD Moving

- 作者：liangliang517（UID 1005779）
- 发布时间：2026-04-19 08:19
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/v4pcu2mh

## 思路
首先先说明输出 `No` 的情况：  
我们先对整个矩阵进行黑白染色，如果 $ \left ( i + j \right ) \bmod 2 = 0$ 则将 $\left ( i,j \right )$ 染成黑色，否则染成白色。    
那么对于 $n \bmod 2 = 1$ 时，会有 $\left \lceil \frac{n^2}{2} \right \rceil$ 个黑块和 $\left \lfloor \frac{n^2}{2} \right \rfloor$ 个白块。由于 $\left ( 1,1 \right )$ 和 $\left ( n,n \right )$ 都为黑块，所以只有黑块数量等于白块数量 $+ 1$ 时，才有可行路线。所以当 $n \bmod 2 = 1$ 时，无论删掉那个块都不行。  
对于 $n \bmod 2 = 0$ 时，会有 $\frac{n^2}{2}$ 个黑块和 $\frac{n^2}{2}$ 个白块。此时我们只有删掉一个白块才能使得黑块数量等于白块数量 $+ 1$。

接下来说明对于输出 `Yes` 的情况如何规划路线：  
我们将这个 $n \times n$ 的矩阵从上往下依次分成 $\frac{n}{2}$ 个 $2 \times n$ 的小矩阵，编号为 $1$ 到 $\frac{n}{2}$。我们记被删除的单元格所属小矩阵 $u$，则 $u = \frac{A - 1}{2} + 1$。  
1.那么对于编号为 $1$ 到 $u - 1$ 的小矩阵，它们的行走路线为：`L` $\times \left ( n - 1 \right )$，`D`，`R` $\times \left ( n - 1 \right )$，`D` $\times 2$。也就是：
|`>`|`>`|`>`|`v`|
|:-:|:-:|:-:|:-:|
|`v`|`<`|`<`|`<`|

2.对于编号为 $u$ 的小矩阵，我们定义一个初始操作序列如下：`DRUR` $\times \left ( \frac{n}{2} - 1 \right )$，`D`。也就是：
|`v`|`>`|`v`||
|:-:|:-:|:-:|:-:|
|`>`|`^`|`v`||

如果我们删除了 $\left ( 2,1 \right )$，那么需要如下操作才行：
|`>`|`v`|`>`|`v`|
|:-:|:-:|:-:|:-:|
||`>`|`^`|`v`|

如果我们删除了 $\left ( 2,3 \right )$，那么需要如下操作才行：
|`v`|`>`|`>`|`v`|
|:-:|:-:|:-:|:-:|
|`>`|`^`||`v`|

那么我们发现，如果 $B = 1$，那么我们就要在初始操作序列的开头加一个 `R`，否则我们就要在初始序列的第 $2 \times r - 3$ 的后面加一个 `R`。  
3.对于编号为 $u + 1$ 到 $\frac{n}{2}$ 的小矩阵，它们的行走路线为：`R` $\times \left ( n - 1 \right )$，`D`，`L` $\times \left ( n - 1 \right )$，`D` $\times 2$。也就是：
|`v`|`<`|`<`|`<`|
|:-:|:-:|:-:|:-:|
|`>`|`>`|`>`|`v`|

**最后输出的时候要注意删去末尾多余的一个 `D`。**
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
long long t,n,l,r,u;
int main(  ){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>t;
	while(t--){
		cin>>n>>l>>r;
		if(n%2||(n%2==0&&l%2==r%2)){
			cout<<"No"<<endl;
			continue;
		}
		cout<<"Yes"<<endl;
		u=(l-1)/2+1;
		for(int i=1;i<u;i++){
			for(int j=1;j<n;j++){
				cout<<'R';
			}
			cout<<'D';
			for(int j=1;j<n;j++){
				cout<<'L';
			}
			cout<<'D';
		}
		if(r==1) cout<<'R';
		for(int j=1;j<=n*2-3;j++){
			if(j%4==1) cout<<'D';
			else if(j%4==3) cout<<'U';
			else cout<<'R';
			if(j==2*r-3) cout<<'R';
		}
		if(u!=n/2) cout<<'D';
		for(int i=u+1;i<=n/2;i++){
			for(int j=1;j<n;j++){
				cout<<'L';
			}
			cout<<'D';
			for(int j=1;j<n;j++){
				cout<<'R';
			}
			if(i!=n/2) cout<<'D';
		}
		cout<<endl;
	}
	return 0;
}
```

---

### 题解 10：题解：AT_abc454_e [ABC454E] LRUD Moving

- 作者：slips（UID 1438920）
- 发布时间：2026-04-19 14:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5938jf9u

拿到这道题我们首先要知道在什么情况下，我们**绝对不可能走到终点**。
我们可以把 $N \times N$ 的网格想象成国际象棋的棋盘，进行黑白交替染色。设坐标为 $(i, j)$，如果 $i + j$ 是偶数我们就涂成**黑格**，如果 $i + j$ 是奇数我们就涂成**白格**。这样起点 $(1, 1)$ 和终点 $(N, N)$ 就都是黑格了。  
因为每次移动只能上下左右，所以我们走的每一步都一定是从黑格走到白格或从白格走到黑格。由于我们从黑格出发，最后又要停在黑格上，这说明我们走过的路径必须是交替的（$B$ 表示黑格，$W$ 表示白格）：

$$B \rightarrow W \rightarrow B \rightarrow \cdots \rightarrow W \rightarrow B$$

这样我们就可以得出**一条合法的路径，经过的黑格数量必定比白格数量多 $1$**。

接下来分情况讨论：  
如果 $N$ 是**奇数**：网格总面积也是奇数。总黑格比总白格多 $1$。如果我们挖掉一个格子 $(A, B)$，剩下的总格子数就是偶数。但是在一个偶数长度的交替路径里，黑格和白格的数量一定完全相等。这就和我们黑比白多 $1$ 的规律冲突了。所以此时**永远无解**。  
如果 $N$ 是**偶数**：网格总面积也是偶数。总黑格和总白格数量相等。挖掉 $(A, B)$ 后，剩下奇数个格子。为了满足黑格比白格多 $1$，我们挖掉的必须是一个白格。这说明着它的坐标和必须满足 $A + B$ 是奇数。

**结论**：当 $N$ 是偶数且 $A + B$ 是奇数时才有解（输出 `Yes`），否则全部输出 `No`。

确定了有解之后，我们就需要知道怎么构造这条 $N^2 - 2$ 步的路径了。  
$N$ 最大到 $1000$，暴力肯定会超时。既然 $N$ 是偶数，我们可以把整个网格分成多个 $2 \times 2$ 的小块，每次剥掉边缘的两行或两列把大网格缩小，直到它剩下一个 **$2 \times 2$ 的核心块。**

我们可以维护一个“取景框”（上边界 $r_1$，下边界 $r_2$，左边界 $c_1$，右边界 $c_2$）。
假设障碍物 $(A, B)$ 在网格的中间。  
如果 $A - r_1 \ge 2$，我们就用蛇形走位（右……右、下、左……左、下）把这 $2$ 行填满。走完后，起点平移到了第 $3$ 行的最左侧，相当于上边界往下压缩了 $2$ 行。  
同理，如果 $B - c_1 \ge 2$，用蛇形走位（下……下、右、上……上、右）填满左侧 $2$ 列。  
当我们切除底部 $2$ 行或右侧 $2$ 列时其实就是在计划**终点前最后几步**怎么走。因此我们可以把这部分路线存进一个**后缀数组**里，等最后拼接时再**倒序**拿出来。

不断循环这四个操作，取景框会越缩越小，最后一定会框住一个 $2 \times 2$ 的区域，且 $(A, B)$ 就在这个区域内。

当网格缩小到 $2 \times 2$ 时，我们刚好站在它的左上角。
我们知道，$(A, B)$ 的坐标和满足 $A + B$ 是奇数，所以在这个 $2 \times 2$ 块里，它只能在白格子中，就是它**只能在右上角或左下角**。

* 如果 $(A, B)$ 在右上角我们就走 `DR`，避开它到达右下角。
* 如果 $(A, B)$ 在左下角我们就走 `RD`，到达右下角。

最后，把**前半段路线，核心块路线，后半段路线**拼接起来就是最终答案。

## C++ 满分代码

```cpp
#include <iostream>
#include <vector>
#include <string>

using namespace std;

void solve(){
    int n, a, b;
    cin>>n>>a>>b;
    if(n%2||(a+b)%2==0){
        cout<<"No"<<endl;
        return;
    }
    cout<<"Yes"<<endl;
    int r1=1, r2=n, c1=1, c2=n;
    string ans1="";
    vector<string> ans2;
    while(true){
        int R=r2-r1+1;
        int C=c2-c1+1;
        if(a-r1>=2){
            ans1.append(C-1, 'R');
            ans1+='D';
            ans1.append(C-1, 'L');
            ans1+='D';
            r1+=2;
        }else if(r2-a>=2){
            string s="D";
            s.append(C-1, 'L');
            s+='D';
            s.append(C-1, 'R');
            ans2.push_back(s);
            r2-=2;
        }else if(b-c1>=2){
            ans1.append(R-1, 'D');
            ans1+='R';
            ans1.append(R-1, 'U');
            ans1+='R';
            c1+=2;
        }else if(c2-b>=2){
            string s="R";
            s.append(R-1, 'U');
            s+='R';
            s.append(R-1, 'D');
            ans2.push_back(s);
            c2-=2;
        }else break;
    }
    if(a==r1&&b==c2)ans1+="DR";
    else ans1+="RD";
    cout<<ans1;
    for(int i=ans2.size()-1; i>=0; i--) cout<<ans2[i];
    cout<<endl;
}

int main(){
    ios::sync_with_stdio(false);cin.tie(0);
    int t;
    cin>>t;
    while(t--)solve();
    return 0;
}
```
关注 A8cde 喵 关注 A8cde 谢谢喵

---

### 题解 11：题解：AT_abc454_e [ABC454E] LRUD Moving

- 作者：Camellia2025（UID 1039923）
- 发布时间：2026-04-19 08:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s60zlnzh

### 闲话

这个样例属实是水了一点，害得我三发罚时。

### 正文

先判断什么时候有解。

不难发现，当 $n$ 为奇数时一定无解，并且当 $a$ 和 $b$ 的奇偶性相同的时候也无解，这个东西严格证起来挺费时间的，建议手模几组数据看看。

然后就是路径问题。

因为 $a$ 与 $b$ 奇偶性不同，所以必定一奇一偶，故此分。

当 $a$ 为奇数时，我们可以通过向“下走到尽头，向右，向上走到尽头，向右”的这样一组操作，走到 $b - 1$ 列，然后可以通过几组“右下左下”走到避开格的左边面那个格，然后就可以走“下右”，走到避开格的下面一个格子，然后就可以用几组“下左下右”来走到 $b$ 列的最下边的格子，最后再来几组“向右，向上走到尽头，向右，向下走到尽头”就可以了。

当 $b$ 为奇数时同理。

### code 

```
#include <bits/stdc++.h>

using namespace std;

const int N = 1010;

int n, a, b;

void solve () {
	cin >> n >> a >> b;
	if (n & 1 or !(n & 1) and !((a + b) & 1)) cout << "No";
	else {
		cout << "Yes" << endl;
		if (a & 1) {
			for (int i = 1; i + 2 < b; i += 2) {
				for (int j = 1; j < n; ++ j) cout << 'D'; cout << 'R';
				for (int j = 1; j < n; ++ j) cout << 'U'; cout << 'R';
			}
			for (int i = 1; i < a; i += 2) cout << "RDLD";
			for (int i = a; i + 2 < n; i += 2) cout << "DRDL";
			cout << "DR";
			for (int i = b; i + 2 <= n; i += 2) {
				cout << 'R'; for (int j = 1; j < n; ++ j) cout << 'U'; 
				cout << 'R'; for (int j = 1; j < n; ++ j) cout << 'D';
			} 
		} 
		if (b & 1) {
			for (int i = 1; i + 2 < a; i += 2) {
				for (int j = 1; j < n; ++ j) cout << 'R'; cout << 'D';
				for (int j = 1; j < n; ++ j) cout << 'L'; cout << 'D';
			}
			for (int i = 1; i < b; i += 2) cout << "DRUR";
			for (int i = b; i + 2 < n; i += 2) cout << "RDRU";
			cout << "RD";
			for (int i = a; i + 2 <= n; i += 2) {
				cout << 'D'; for (int j = 1; j < n; ++ j) cout << 'L'; 
				cout << 'D'; for (int j = 1; j < n; ++ j) cout << 'R';
			} 
		}
	}
	cout << endl;
}

int main () {
	ios :: sync_with_stdio (false), cin.tie (0), cout.tie (0);
	
	int t;
	cin >> t;
	while (t --) solve ();
	
	return 0;
}
```

---

### 题解 12：题解：AT_abc454_e [ABC454E] LRUD Moving

- 作者：zhujianheng（UID 941743）
- 发布时间：2026-04-19 11:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1iu69tpg

还不错的构造题。我们考虑对整个图进行黑白染色，$(i+j) \bmod 2=0$ 的为黑色，否则为白色。显然有一个性质，只有白色的数量恰好为黑色的数量减 $1$ 才能够满足。

考虑分讨。$n \bmod 2=1$ 的情况下，原图的白块比黑块少 $1$ 个，但需要去除一个黑格或白格，所以不可能有解。如果 $n \bmod 2=0$，那么原图白块、黑块数量相等，只能去掉一个白格。故原题有解等价于 $n \bmod 2=0,(a+b) \bmod 2=1$。

考虑构造，以两行为一组，在第 $a$ 行前面这些组就直接走蛇形，然后剩下的再分讨。$a \bmod 2=0$ 也就是 $a$ 是这组第二行时，显然 $b \bmod 2=1$。我们在前面一路走 $2$ 列为一组的蛇形，显然可以走到 $(a-1,b)$ 这个点，直接再往右走，然后继续按照蛇形去走即可。

如果第 $a$ 行是上面这一行，也就是 $a \bmod 2=1$，则显然蛇形会通过 $(a,b-1)$ 这个点，于是我们通过 DRRUR 这个字符串，就到达了 $(a,b+2)$ 这个点，继续蛇形往复即可，注意特判 $b=n$ 的情况。

然后我们向下走一步就走到了下一组的开头（注意特判 $a$ 这一组就是最后一组的情况，也就是 $a=n-1$ 或 $a=n$），继续通过上述蛇形方式，上一行往左，下一行往右，这样走就可以走到 $(n,n)$ 并在 $n^2-2$ 步内过所有 $n^2-1$ 个点。

时间复杂度 $O(\sum n^2)$。

---

