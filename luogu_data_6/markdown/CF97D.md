# CF97D Robot in Basement

- 难度：省选/NOI−（difficulty=6）
- 标签：模拟
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF97D

## 题目描述

教授又一次把他的家用机器人弄丢了。在思考了一番后，教授意识到他把机器人落在了地下室。

教授家的地下室表示为一个 $n \times m$ 的矩形，被划分为 $1 \times 1$ 的方格。有些方格是墙，不可通过；其余方格可以通过。你可以从任意可通过的方格，经过相邻且可通过的方格，走到另一个可通过的方格。其中有一个可通过的方格是地下室的出口。机器人正好被放置在某一个可通过的方格上，机器人也可能一开始就在出口方格上。

教授害怕晚上到黑暗的地下室去找机器人。然而，他有地下室的平面图和机器人的遥控器。通过遥控器，教授可以向机器人发送信号，让它向左、右、上、下移动一个方格。当机器人收到信号时，如果指定方向上相邻的方格可通过，则机器人会朝该方向移动，否则保持原地不动。

教授在纸上写了一串共 $k$ 条指令。他认为这串指令无论机器人的初始位置在哪里，都能把机器人带到地下室的出口。教授又编写了一个机器人，根据纸上的指令操作遥控器。教授正准备运行该程序，然后安心睡觉，这时他突然灵机一动。

每执行一条指令都要消耗一些能量，教授不想月底收到巨额电费账单。因此，他想知道，在他写下的指令序列中，最短的前缀长度是多少，可以保证无论机器人最初在哪个可通过的方格，执行完这一部分指令后，机器人都一定会出现在出口格子上。请你来帮教授解决这个难题。

## 输入格式

第一行包含三个整数 $n$、$m$ 和 $k$（$3 \leq n, m \leq 150$，$1 \leq k \leq 10^{5}$）。接下来 $n$ 行，每行有 $m$ 个字符，描述了教授家的地下室："#" 表示墙，不可通过；"." 表示可通过方格；"E" 表示出口（该格子也可通过）。任意两个可通过的格子都是连通的，矩形四周的格子都是墙。出口格子在地下室中唯一。最后一行有 $k$ 个字符，表示教授写下的指令序列，"L"、"R"、"U"、"D" 分别表示左、右、上、下。

## 输出格式

输出能够保证不管机器人初始位置如何，最终将机器人带到出口的最短前缀长度。如果教授搞错了，即不存在这样的前缀（包括完整序列），输出 $-1$。如果只有一个可通过的格子且该格子就是出口，输出 $0$。

## 样例

### 样例输入 #1

```text
5 5 7
#####
#...#
#...#
#E..#
#####
UULLDDR
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
5 5 7
#####
#.#.#
#...#
#E..#
#####
UULLDDR
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
5 3 2
###
#.#
#.#
#E#
###
DD
```

### 样例输出 #3

```text
2
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：CF97D Robot in Basement

- 作者：huhaoming2011（UID 1064579）
- 发布时间：2026-08-26 16:12
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4b7waag9

# CF97D Robot in Basement

简单题……

首先考虑暴力怎么做：最初给每个合法的位置（即 `.` 或 `E` 的位置，反之即 `#`）打上一个标记，表示机器人，然后模拟它们的行动即可。时间复杂度是 $O(nmk)$ 的，显然不可以通过……

考虑优化：每个位置只有两种状态，有或没有机器人，那么可以用二进制做。同时要求可以优化时间复杂度，很容易想到 $bitset$，时间复杂度便被优化到了 $O(\frac{nmk}{w})$。

具体操作详见代码注释（注意位移的方向）。

```cpp
#include<bits/stdc++.h>
using namespace std;

const int N = 150 + 7;
const int M = 1e5 + 7;

int n, m, k, epos;
char s[N][N], t[M];

bitset<N * N> p, can, cant;
// p 是当前状态，can 是可放机器人的状态，cant 是不可放的状态

signed main()
{
	scanf("%d%d%d", &n, &m, &k);
	for(int i = 1; i <= n; i++)
	{
		scanf("%s", s[i] + 1);
		for(int j = 1; j <= m; j++)
		{
			int pos = (i - 1) * m + j;
			if(s[i][j] == '#') cant[pos] = 1;
			if(s[i][j] != '#') p[pos] = can[pos] = 1;
			if(s[i][j] == 'E') epos = pos;
		}
	}
	if(can.count() == 1 and can[epos] == 1)
	{
		puts("0");
		return 0;
	}
	scanf("%s", t + 1);
	for(int i = 1; i <= k; i++)
	{
        // 前面是直接位移，后面是将不合法的位移放回原位
		if(t[i] == 'R') p = ((p << 1) & can) | (((p << 1) & cant) >> 1); 
		if(t[i] == 'L') p = ((p >> 1) & can) | (((p >> 1) & cant) << 1);
		if(t[i] == 'D') p = ((p << m) & can) | (((p << m) & cant) >> m);
		if(t[i] == 'U') p = ((p >> m) & can) | (((p >> m) & cant) << m);
		if(p.count() == 1 and p[epos] == 1)
		{
			printf("%d", i);
			return 0;
		}
	}
	puts("-1");
	return 0;
}

```

谢谢观看！

---

### 题解 2：题解：CF97D Robot in Basement

- 作者：yansongyi123（UID 1685574）
- 发布时间：2025-09-14 22:19
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/v554h6tm

## 题意与思路

考虑怎么暴力，就是先在所有非障碍格子上全放上机器人，然后枚举每一步，枚举每个机器人移动这一步，直到所有机器人都在出口位置。复杂度是 $O(nmk)$ 的。

怎么优化呢，注意到每次移动都是所有机器人一起向同一个方向移动，而我们只关心每个位置上是否有机器人。可以用 $bitset$ 优化每次移动。把格子编好号后，向上移动就是整体右移 $m$ 位，向左走就是整体右移一位…
还有个问题是，机器人不能往障碍上走。我们可以先把能走的机器人走过去，然后把会撞墙的机器人补回来。复杂度 $O(\frac{nmk}{w})$。

## 代码

```cpp
//934ms 0KB
#include <cstdio>
#include <bitset>
#include <cstring>
const int N=153;
 
std::bitset<N*N> can,ban,now;
 
int main()
{
    static char s[100005];
    int n,m,K,pos=0; scanf("%d%d%d",&n,&m,&K);
    for(int i=1,now=0; i<=n; ++i)
    {
        scanf("%s",s+1);
        for(int j=1; j<=m; ++j,++now)
        {
            s[j]=='#'?ban[now]=1:can[now]=1;
            if(s[j]=='E') pos=now;
        }
    }
    if(can.count()==1&&can[pos]==1) return putchar('0'),0;
    now=can; scanf("%s",s+1);
    for(int i=1,l=K; i<=l; ++i)
    {
        switch(s[i])
        {
            case 'U': now=(now>>m&can)|(now&(ban<<m)); break;
            case 'D': now=(now<<m&can)|(now&(ban>>m)); break;
            case 'L': now=(now>>1&can)|(now&(ban<<1)); break;
            case 'R': now=(now<<1&can)|(now&(ban>>1)); break;
        }
        if(now.count()==1&&now[pos]==1) return printf("%d\n",i),0;
    }
    puts("-1");
 
    return 0;
}
```

### 小小的祈愿

好不容易写的题解，求题解大大的通过！！！

新人上手，求关注，关后必互关！！！

---

### 题解 3：CF97D 题解

- 作者：zhangbo1000（UID 760291）
- 发布时间：2023-12-02 12:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dl5plh6k

[题目传送门](https://www.luogu.com.cn/problem/CF97D)

update 2024.3.21 重新提交以去除旧博客分类。

update 2024.1.24：
1. 修正了行间代码格式，去除了不应有的空格。

2. 修复了“题目传送门”的链接。

~~题目翻译 Latex 好像炸了。~~

一个简单的暴力解法就是把每个位置所有的能到终点的步数给处理出来，但是这样时空的复杂度都是 $\Theta(nml)$。最大 $2.25\times 10^{9}$，过不了。

然后发现各个机器的移动是相互独立的，可以重叠，而且两个机器的某一步如果走到了一个地点，那么它们接下来所有的移动都是一样的，所以我们可以把所有机器摆上一起走，空间复杂度就可以接受了，只需一个 `bool` 数组存下所有机器人当前位置即可。

但时间还是很炸裂，~~吸口氧气？，~~卡卡常数？

用 `bitset` 。

`bitset` 是 c++ 中一个很好有的 STL 容器，类似一维 `bool` 数组，用 $1$ bit 存储一个元素，时间和空间常数极小，用上 `bitset` 的埃氏筛质数甚至 $\Theta(n\log\log{n})$ 能过 $n=10^8$ 的数据，并且支持位运算（比如 ```<<``` 能将其中所有元素右移一位，像对整数一样。）

但是这东西不支持二维的（各位可以试一下开 `bitset` 的数组，真的跑的非常慢，还不如 `bool` 数组。），我们映射一下，把第 $i$ 行第 $j$ 列映射到第 $i\times m+j$ 个元素，然后竖着走 $1$ 格改为横着走 $m$ 格。（那走到一行末尾怎么办？**注意题目保证了边界都是墙。**）

现在时间基本可以了，看一看怎么模拟，注意 `bitset` 用 $1$ 字节存 $8$ 个元素，本题中一个 $n\times m$ 大小的 `bitset` 才大概 $2.8 $ kB ，可以随便来个~~成千上百~~好几个。

我们开几个，下面 $robots$ 存当前位置，$tmp$ 存所有能走的格，$qiang$ 存墙，$end$ 存终点。以 U 操作为例：

不考虑墙明显走完在 `robots>>m`，必须走到的位置能走则是 `(robots>>m)&tmp`，走不了停在原地的一定是墙下方一格处，即 `robots&(qiang<<m)`，两者合并后即`((robots>>m)&tmp)|(robots&(qiang<<m))`。

其它操作也大同小异，向下/右就把 `<<` 和 `>>` 互换，横着走就把 $m$ 换成 $1$。我们发现全程 $qiang$ 是不变的，因此可以将 `qiang<<m,qiang>>m,qiang<<1,qiang>>1`，四个预处理出来，反正这题空间大。

某一步数是解的判断也简单，明显此时 $end=robots$。

使用 `bitset` 的位运算常数极小，复杂度一般写成 $\Theta(\dfrac{n}{w})$
，其中 $w$ 为 $64$ 或 $32$，那么本算法总复杂度为 $\Theta(\dfrac{nml}{w})$。

最终代码：

```cpp
#include<iostream>
#include<cstdio>
#include<cmath>
#include<cmath>
#include<bitset>
using namespace std;
#define M 151
#define end _end
char a[M][M];
bitset<25000>robots,tmp,qiang,end,qiang1,qiang2,qiang3,qiang4;
#define N 100001
char change[N];
int main(){
	int n,m,l;
	scanf("%d%d%d",&n,&m,&l);
	for(int i=1;i<=n;i++){
		getchar();
		for(int j=1;j<=m;j++){
			scanf("%c",&a[i][j]);
			if(a[i][j]=='#')robots[i*m+j]=0,qiang[i*m+j]=1;
			else robots[i*m+j]=1;
			if(a[i][j]=='E')end[i*m+j]=1;
		}
	}
	tmp=robots;
	qiang1=qiang<<m;
	qiang2=qiang>>m;
	qiang3=qiang<<1;
	qiang4=qiang>>1;
	scanf("%s",change);
	for(int i=0;i<l;i++){
		if(end==robots){
			printf("%d",i);
			return 0;
		}
		switch(change[i]){
		case 'U':{
			robots=((robots>>m)&tmp)|(qiang1&robots);
			break;
		}
		case 'D':{
			robots=((robots<<m)&tmp)|(qiang2&robots);
			break;
		}
		case 'L':{
			robots=((robots>>1)&tmp)|(qiang3&robots);
			break;
		}
		case 'R':{
			robots=((robots<<1)&tmp)|(qiang4&robots);
			break;
		}
		}
	}
	if(end==robots){
		printf("%d",l);
	}
	else cout<<-1;
	return 0;
}
```

---

### 题解 4：题解：CF97D Robot in Basement（*2700）

- 作者：Priestess_SLG（UID 1254235）
- 发布时间：2025-02-25 12:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/awktm1l2

直接暴力模拟时间复杂度为 $O(nml)$，显然过不去。因此考虑优化。发现若两个机器人移动到同一个位置，那么她们之后移动的状态也必然完全相同，可以合并，即只需要记录某一个位置是否存在机器人即可，不需要计数。因此考虑到用 bitset 优化，记录终止状态即只有 `E` 位置有机器人，所有机器人可在的位置集合 `rob`，当前所有机器人所在位置集合 `nrb`，机器人不能走到的位置集合 `blk`。循环枚举每一个操作，若某一个时刻第一次发现 `nrb == E` 表达式成立，则直接输出当前执行的操作数作为前缀的长度即可。否则，分类讨论四个方向，用 bitset 暴力模拟机器人会移动到的位置即可。时间复杂度为 $O(\frac{nml}\omega)$，具体参见代码。

```cpp
#pragma GCC optimize(3, "Ofast", "inline")
#include <bits/stdc++.h>
// #define int long long
using namespace std;
const int N = 155;
const int mod = 1e9 + 7;
char s[N][N];
int id[N][N], idx;
bitset<N * N> block, rob;
signed main() {
    cin.tie(0)->sync_with_stdio(false);
    int n, m, l, ex = -1, ey = -1;
    cin >> n >> m >> l;
    for (int i = 1; i <= n; ++i)
        for (int j = 1; j <= m; ++j) id[i][j] = ++idx;
    for (int i = 1; i <= n; ++i)
        for (int j = 1; j <= m; ++j) {
            cin >> s[i][j];
            if (s[i][j] == '#') block[id[i][j]] = 1;
            else rob[id[i][j]] = 1;
            if (s[i][j] == 'E') ex = i, ey = j;
        }
    bitset<N * N> Final; Final[id[ex][ey]] = 1;
    string op; cin >> op;
    auto nrb = rob;
    for (int i = 0; i < op.size(); ++i) {
        if (nrb == Final) {
            cout << i << '\n';
            return 0;
        }
        if (op[i] == 'L') {
            nrb = ((nrb >> 1) & rob) | (nrb & (block << 1));
        } else if (op[i] == 'R') {
            nrb = ((nrb << 1) & rob) | (nrb & (block >> 1));
        } else if (op[i] == 'U') {
            nrb = ((nrb >> m) & rob) | (nrb & (block << m));
        } else {
            nrb = ((nrb << m) & rob) | (nrb & (block >> m));
        }
    }
    if (nrb == Final) {
        cout << op.size() << '\n';
    } else {
        cout << "-1\n";
    }
    return 0;
}
```

---

### 题解 5：题解 CF97D 【Robot in Basement】

- 作者：傅思维666（UID 175131）
- 发布时间：2020-11-30 19:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0ygwzg94

## 题解：

暴力的思路是一个一个按序列模拟。但是很容易发现的性质是各个机器人的行动是互相独立的，不存在谁挡谁路的情况。这样的话，可以在每个空位都放一个机器人，然后大家同步走，直到大家都重合了并且都到终点了，这时就是最少的步数了。

这也就变成了模拟题。

那么很自然地想到了用0/1表示有没有机器人，然后用位运算模拟就行。

模拟的时候大约遵从以下思路：因为bitset没有二维的，所以先考虑把它映射到一维。然后发现机器人一直在左右上下地动，墙是不动的，比较难维护，所以考虑开3个bitset分别记录墙、机器人、出口。最后，上下左右的模拟需要在一维状态下进行，这里需要特殊注意。

代码：

```cpp
#include<cstdio>
#include<bitset>
using namespace std;
const int maxn=155;
const int maxm=1e5+5;
int n,m,k;
int id[maxn][maxn];
char s[maxm];
bitset<50005> a,b,e,mp;
void init()
{
    int tot=0;
    for(int i=1;i<=n;i++)
        for(int j=1;j<=m;j++)
            id[i][j]=tot++;
}
int main()
{
    scanf("%d%d%d",&n,&m,&k);
    init();
    for(int i=1;i<=n;i++)
    {
        scanf("%s",s+1);
        for(int j=1;j<=m;j++)
        {
            if(s[j]=='#')
                mp[id[i][j]]=1;
            else
                a[id[i][j]]=1;
            if(s[j]=='E')
                e[id[i][j]]=1;
        }
    }
    scanf("%s",s+1);
    b=a;
    for(int i=1;i<=k+1;i++)
    {
        if(a==e)
        {
            printf("%d\n",i-1);
            return 0;
        }
        if(s[i]=='U')
            a=(((a>>m)&b)|((mp<<m)&a));
        else if(s[i]=='D')
            a=(((a<<m)&b)|((mp>>m)&a));
        else if(s[i]=='L')
            a=(((a>>1)&b)|((mp<<1)&a));
        else 
            a=(((a<<1)&b)|((mp>>1)&a));
    }
    puts("-1");
    return 0;
}
```

---

