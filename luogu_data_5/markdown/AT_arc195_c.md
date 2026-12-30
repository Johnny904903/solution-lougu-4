# AT_arc195_c [ARC195C] Hamiltonian Pieces

- 难度：提高+/省选−（difficulty=5）
- 标签：构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc195_c

## 题目描述

存在一个纵向有 $10^9$ 格、横向有 $10^9$ 格的棋盘，以及 $R$ 个红色棋子和 $B$ 个蓝色棋子。其中满足 $2 \leq R + B$。棋盘从上往下第 $r$ 行、从左往右第 $c$ 列的格子称为格子 $(r, c)$。红色棋子每步可纵向或横向移动 1 格，蓝色棋子每步可斜向移动 1 格。更准确地说：
- 位于格子 $(r, c)$ 的红色棋子可一步移动到 $(r+1, c)$、$(r, c+1)$、$(r-1, c)$、$(r, c-1)$（若目标格子存在）。
- 位于格子 $(r, c)$ 的蓝色棋子可一步移动到 $(r+1, c+1)$、$(r+1, c-1)$、$(r-1, c+1)$、$(r-1, c-1)$（若目标格子存在）。

现在需要将所有 $(R+B)$ 个棋子以任意顺序放置在棋盘上，且必须满足以下条件：
1. 每个格子最多放置 1 个棋子。
2. 对于每个 $i$（$1 \leq i \leq R+B-1$），第 $i$ 个放置的棋子必须能够一步移动到第 $(i+1)$ 个放置的棋子所在的格子。
3. 第 $(R+B)$ 个放置的棋子必须能够一步移动到第 1 个放置的棋子所在的格子。

请判断是否存在满足条件的放置方式。若存在，请给出一种具体方案。

给定 $T$ 个测试用例，请分别解答。

## 输入格式

输入通过标准输入给出，格式如下：

> $ T $  
> $\mathrm{case}_1$  
> $\mathrm{case}_2$  
> $\vdots$  
> $\mathrm{case}_T$

每个测试用例的格式为：

> $ R $ $ B $

## 输出格式

对每个测试用例按顺序输出答案，用换行分隔。

若不存在满足条件的放置方式，输出 `No`。

若存在，按以下格式输出：

> Yes  
> $ p_1 $ $ r_1 $ $ c_1 $  
> $\vdots$  
> $ p_{R+B} $ $ r_{R+B} $ $ c_{R+B} $

其中：
- $ p_i $ 表示第 $i$ 个放置的棋子类型（红棋为 `R`，蓝棋为 `B`）
- $ r_i, c_i $ 是 $1 \leq r_i, c_i \leq 10^9$ 的整数，表示第 $i$ 个棋子放置在格子 $(r_i, c_i)$

## 样例

### 样例输入 #1

```text
3
2 3
1 1
4 0
```

### 样例输出 #1

```text
Yes
B 2 3
R 3 2 
B 2 2
B 3 3
R 2 4
No
Yes
R 1 1
R 1 2
R 2 2
R 2 1
```

## 提示

### 约束条件
- $ 1 \leq T \leq 10^5 $
- $ 0 \leq R, B $
- $ 2 \leq R + B \leq 2 \times 10^5 $
- 所有测试用例的 $ R + B $ 总和不超过 $ 2 \times 10^5 $
- 输入值均为整数

### 样例解释 1

第一个测试用例中，棋盘左上角 $4 \times 5$ 区域的布局如下：

```
.....
.BBR.
.RB..
.....
```

其中：
- `R` 表示红棋
- `B` 表示蓝棋
- `.` 表示空位

第二个测试用例不存在满足条件的放置方式。

翻译由 DeepSeek R1 完成

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：[Solution] ARC195C Hamiltonian Pieces

- 作者：cherry2010（UID 794871）
- 发布时间：2025-03-25 09:06
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/cvj1hq0x

[[ARC195C] Hamiltonian Pieces](https://www.luogu.com.cn/problem/AT_arc195_c)

构造题。

如果画完样例没有什么通用的思路，那就先看看只有红格子或者只有蓝格子的情况。

只有红格子如下图所示。格子上的标号为安放顺序。根据图片容易得到有解的条件是 $2\mid R$。

![](https://pic1.imgdb.cn/item/67e203850ba3d5a1d7e2c9fb.png)

同理，只有蓝格子如下图所示。根据图片容易得到有解的条件是 $2\mid B$。

![](https://pic1.imgdb.cn/item/67e203a60ba3d5a1d7e2ca04.png)

然后考虑既有红格子也有蓝格子的情况，我们尝试着把上面两图拼接一下，如下图所示。这种构造方案的条件是 $2\mid R$ 且 $2\mid B$。

![](https://pic1.imgdb.cn/item/67e2054d0ba3d5a1d7e2ca9a.png)

但是样例中的 2 个红色，3 个蓝色就不满足上方的情况。尝试对上图进行微调，如下图所示，便有 $2\mid R$ 且 $2\nmid B$ 的构造方案。

![](https://pic1.imgdb.cn/item/67e203c30ba3d5a1d7e2ca22.png)

画图感性理解完了，那么剩下的情况是否有可能合法呢？我们设 $(x_i,y_i)$ 表示第 $i$ 个格子的坐标，其中 $(x_{R+B+1},y_{R+B+1})=(x_1,y_1)$。如果放置了红格子，$x_i+y_i$ 的奇偶性与 $x_{i+1}+y_{i+1}$ 不同；而如果放置了蓝格子就相同。因为 $(x_{R+B+1},y_{R+B+1})=(x_1,y_1)$，所以必然有 $2\mid R$。同理，当 $R=0$ 时，必然有 $2\mid B$。所以有解的只有上方图片展示的情况。

[Code](https://atcoder.jp/contests/arc195/submissions/64171900)

---

### 题解 2：题解：AT_arc195_c [ARC195C] Hamiltonian Pieces

- 作者：Twig_K（UID 252664）
- 发布时间：2025-03-25 12:35
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/3zcqzi52

### 题意

给定 $10^9 \times 10^9$ 的棋盘，$R$ 个红棋和 $B$ 个蓝棋子，红棋一步可以到**上下左右**四个格子，蓝棋一步可以到**左上、左下、右上、右下**四个格子。

请你决定 $R+B$ 个棋子的**摆放位置**和**摆放顺序**，使得每个棋子走一步可以到下一个棋子的位置。特别地，最后一个棋子走一步要能到第一个棋子的位置。棋子不能重叠。

多组数据，输出方案或判断无解。$2 \leq R+B \leq 2 \times 10^5$。

### 题解

下文坐标描述都是在平面直角坐标系下。

#### 先来考虑一定无解的情况。

最后一定要走到初始点，所以 $x$ 轴方向和 $y$ 轴方向的步数和为**偶数**。蓝棋单步的位移满足 $|\Delta b_x|+|\Delta b_y|=2$ 为偶数，红棋单步 $|\Delta r_x|+|\Delta r_y|=1$。

因此，**若 $R$ 为奇数，则无解。**

再考虑一种特殊情况：**若 $R=0$，则 $B$ 为奇数时无解。**

#### 再看有解情况的构造。

如果 $R=0$ 且 $B$ 为偶数，是一定有解的，构造也非常简单，斜着摆一个宽为 $2$ 的矩形即可。

**这启发我们构造宽为 $2$ 的红色矩形，和宽为 $2$ 的斜放的蓝色矩形。**

于是很自然地有了下图的构造（其中若 $B$ 为偶数，就删去绿色的点）：

![](https://cdn.luogu.com.cn/upload/image_hosting/r0wjtchi.png)


### 代码

[**Code.**](https://atcoder.jp/contests/arc195/submissions/64152140)

---

### 题解 3：题解：AT_arc195_c [ARC195C] Hamiltonian Pieces

- 作者：Crazyouth（UID 766339）
- 发布时间：2025-03-25 15:34
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/r4gq3b24

## 分析

先判断是否有解。

- $r=0$，此时必有 $2|b$，否则一个蓝色的格子将对坐标 $x,y$ 都加或减一，若 $b$ 不是偶数则最终位移为奇数，必不为 $0$。
- $r\ne 0$，此时有 $2|r$，否则一个蓝色的格子使曼哈顿距离变化 $2$，一个红色格子是曼哈顿距离变化 $1$，最终变化出来结果是个奇数，必不与原先坐标相等。

所以当 $r=0$ 且 $b$ 为奇数时或 $r$ 为奇数时无解，下面构造有解时的答案。

- $r=0$，此时我们把蓝色格子连成一下这种规律即可。![](https://cdn.luogu.com.cn/upload/image_hosting/kwwe3p6f.png?x-oss-process=image/resize,m_lfit,h_170,w_225)
- $r\ne0$，由于 $r$ 是偶数，不难想到把红色块排成 $2\times(\frac r 2)$ 的矩形，然后蓝色块也能填出来了。
1. $b$ 为奇数：（特判 $b=1$，这里展示的是 $b\ne1$）

![](https://cdn.luogu.com.cn/upload/image_hosting/1lk4norw.png?x-oss-process=image/resize,m_lfit,h_170,w_225)


2. $b$ 为偶数：

![](https://cdn.luogu.com.cn/upload/image_hosting/7yn5h1nq.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

（上面两个图均由左下角的红色开始，经过所有红色格子，经过所有蓝色格子，回到左下角红色格子）

## AC Code
```cpp
#include <bits/stdc++.h>
using namespace std;
void solve()
{
	int r,b;
	cin>>r>>b;
	if(r%2||(r==0&&b%2))
	{
		cout<<"No\n";
		return;
	}
	cout<<"Yes\n";
	if(!r)
	{
		int x=1,y=2;
		for(int i=1;i<=b/2;i++)
		{
			cout<<"B "<<x<<' '<<y<<'\n';
			x++;y++;
		}
		y-=2;
		for(int i=1;i<=b/2;i++)
		{
			cout<<"B "<<x<<' '<<y<<'\n';
			x--;
			y--;
		}
		return;
	}
	int x=r/2,y=2;
	for(int i=1;i<=r/2;i++)
	{
		cout<<"R "<<x<<' '<<y<<'\n';
		x--;
	}
	x=1;y=3;
	for(int i=1;i<=r/2;i++)
	{
		cout<<"R "<<x<<' '<<y<<'\n';
		x++;
	}
	if(b==1)
	{
		cout<<"B "<<r/2+1<<' '<<3<<'\n';
		return ;
	}
	if(b&1)
	{
		x=r/2+1;y=3;
		for(int i=1;i<=b/2;i++)
		{
			cout<<"B "<<x<<' '<<y<<'\n';
			x++;y++;
		}
		y-=2;
		for(int i=1;i<=b/2+1;i++)
		{
			cout<<"B "<<x<<' '<<y<<'\n';
			x--;y--;
		}
	}
	else
	{
		x=r/2;y=4;
		for(int i=1;i<=b/2;i++)
		{
			cout<<"B "<<x<<' '<<y<<'\n';
			x++;y++;
		}
		y-=2;
		for(int i=1;i<=b/2;i++)
		{
			cout<<"B "<<x<<' '<<y<<'\n';
			x--;
			y--;
		}
	}
}
int main()
{
	int t;
	cin>>t;
	while(t--) solve();
}

---

### 题解 4：又好玩又简单的构造题，赞美出题人

- 作者：xie_T34（UID 846661）
- 发布时间：2025-03-25 08:59
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/3xl5p55l

非常好玩的一道题，而且实际上也挺简单。

## 题意

你有一个 $10^9$ 行 $10^9$ 列大小的棋盘，第 $r$ 行第 $c$ 列的格子称为 $(r,c)$，现在有 $R$ 枚红色棋子和 $B$ 枚蓝色棋子。红色棋子一次移动可以在水平方向上或竖直方向上移动一格，蓝色棋子一次移动可以在对角线方向上移动一个，现在给出 $R+B$ 个棋子，需要构造一个摆放的方案使得第 $i$ 个棋子能够在一次移动内到达第 $i+1$ 个棋子，第 $R+B$ 个棋子能够在一次移动内到达第 $1$ 个棋子。无解输出 `No`。

## 思路

先判无解，可以手动画一下图，你会发现如果要让棋子能够形成一个环，红色棋子就必须是偶数，小证一下就是设我们的起始点是 $(r,c)$，那么每摆放一个红色棋子就会出现一个偏移量 $\Delta$，想要把 $\Delta$ 抵消就必须摆放等量的红色棋子，而摆放蓝色棋子带来的 $\Delta$ 可以通过两个红色棋子抵消，所以红色棋子的数量必须是偶数。同理，当 $R=0$ 时，蓝色棋子也必须是偶数。而当 $R\not =0$ 时，蓝色棋子可以不是偶数，因为一个蓝色棋子可以用两个红色棋子抵消掉。

无解判完，然后就分类讨论：

- 当 $R\not=0,B=0$ 时，构造一个长方形即可。
```markdown
RRRRRRRR
RRRRRRRR
```
- 当 $R=0,B\not=0$ 时，构造一个斜着的长方形。

```markdown
 B
B B
 B B
  B B
   B B
    B
```
**注意此处不要构造成歪掉的长方形，就是下面这种，这样是错的：**
```markdown
BB
 BB
  BB
   BB
```
~~（我才不会告诉你我因为这个挂了两发。）~~

- 当 $R=0$，$B$ 是偶数时，构造一个平行四边形。

```markdown
  RRRRRRB
 B     B
BRRRRRR
```
注意拐角处的棋子颜色，斜着的边不要全部填成蓝色，不然会拐不过来。

- 当 $R=0$，$B$ 是奇数时。这个情况就挺特殊的了，还记得我上述提到过的**歪掉的长方形**吗？我们仔细观察一下就会发现只要我们把最顶上的一个 `B` 替换成 `R`，就可以实现在 $B$ 是奇数的情况下绕半圈了，此时你会观察到我们只用了一个 `R`，我们再在最底下添加另外一个 `R`，就能够成功地绕回去了，有点类似于梯形。

```markdown
  RB
 BB
BB
R
```
那问题来了，如果 $R\ge 2$ 呢？我们给它的左边接上一个长方形不就好了。
```markdown
        RB
       BB
RRRRRRBB
RRRRRRR
```
当然还有一种构造方法是一个水平的长方形接上一个斜着的长方形，容易看出也是合法的。


```markdown
RRRRB
RRRR B
    B B
     B B
      B
```
到这里思路就全部讲完了，实际上代码实现很简单，相信大家都能写出来，这里就不给出代码了。

---

### 题解 5：题解：AT_arc195_c [ARC195C] Hamiltonian Pieces

- 作者：xzf_200906（UID 529492）
- 发布时间：2025-03-25 21:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/45py17tr

先考虑 $B=0$ 怎么做。我们可以很容易对于 $R$ 是偶数的情况构造出解。如果 $R$ 是奇数，那么考虑对格子进行棋盘状的黑白染色，如下图：

![](https://cdn.luogu.com.cn/upload/image_hosting/5u6uyt29.png)

由于每加入一个红色格子就会导致当前格的颜色反转，所以红色格子必须有偶数个。并且由于蓝色格子不会改变当前的颜色，故在任何情况下有奇数个红色格子都是无解的。

再考虑 $R=0$ 的情况。我们同样可以对 $B$ 为偶数的情况构造出方案。并且我们可以进行下面的染色以证明当 $R=0$ 且 $B$ 为奇数的情况无解：

![](https://cdn.luogu.com.cn/upload/image_hosting/qrjiyvmg.png)

对于剩下的情况，我们猜想它是必定有解的，并且红色和蓝色分别是一段连续段。那么我们就要使用红色格子根据蓝色格子的奇偶性把起点和终点视情况调整到在第二种染色方案中相同或不同颜色的格子。稍加思考不难得出以下方案：

![](https://cdn.luogu.com.cn/upload/image_hosting/295qi5of.png)

于是这题就写完了。具体细节可以参考代码。
```cpp
#include <bits/stdc++.h>
#define LL long long
using namespace std;
int a[1000000],to[1000000],f[1000000][2];
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	int T;
	cin>>T;
	while(T--){
		int r,b;
		cin>>r>>b;
		if(r&1){
			cout<<"No\n";
			continue;
		}
		if(b==0){
			cout<<"Yes\n";
			for(int i=1;i<=(r>>1);i++) cout<<"R "<<1<<' '<<i<<'\n';
			for(int i=1;i<=(r>>1);i++) cout<<"R "<<2<<' '<<(r>>1)-i+1<<'\n';
		}
		else if(r==0){
			if(b&1){
				cout<<"No\n";
				continue;
			}
			cout<<"Yes\n";
			for(int i=1;i<=(b>>1);i++) cout<<"B "<<i+1<<' '<<i<<'\n';
			for(int i=1;i<=(b>>1);i++) cout<<"B "<<(b>>1)-i+1<<' '<<(b>>1)-i+2<<'\n';
		}
		else if(b&1){
			cout<<"Yes\n";
			cout<<"R "<<1<<' '<<(r>>1)+1<<'\n';
			for(int i=1;i<=(r>>1);i++) cout<<"R "<<1<<' '<<(r>>1)-i+1<<'\n';
			for(int i=1;i<(r>>1);i++) cout<<"R "<<2<<' '<<i<<'\n';
			int shx=2,shy=(r>>1);
			for(int i=1;i<=(b>>1)+1;i++) cout<<"B "<<i-1+shx<<' '<<i-1+shy<<'\n';
			shx=1,shy=(r>>1)+1;
			for(int i=1;i<=(b>>1);i++) cout<<"B "<<(b>>1)-i+1+shx<<' '<<(b>>1)-i+1+shy<<'\n';
		}
		else{
			cout<<"Yes\n";
			for(int i=1;i<=(r>>1);i++) cout<<"R "<<1<<' '<<(r>>1)-i+1<<'\n';
			cout<<"R "<<2<<' '<<1<<'\n';
			for(int i=1;i<(r>>1);i++) cout<<"R "<<3<<' '<<i<<'\n';
			int shx=3,shy=(r>>1);
			for(int i=1;i<=(b>>1);i++) cout<<"B "<<i-1+shx<<' '<<i-1+shy<<'\n';
			shx=1,shy=(r>>1);
			for(int i=1;i<=(b>>1);i++) cout<<"B "<<(b>>1)-i+1+shx<<' '<<(b>>1)-i+1+shy<<'\n';
		}
	}
	return 0;
}
```

---

### 题解 6：题解：AT_arc195_c [ARC195C] Hamiltonian Pieces

- 作者：Big_Dinosaur（UID 835600）
- 发布时间：2025-03-25 20:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2knkf9ol

## 无解判断
1. $R$ 不是 $2$ 的倍数。
2. $R=0$ 且 $B$ 不是 $2$ 的倍数。

证明：

对于第一条，可以发现每经过一次红色棋子，$x+y$ 奇偶性相反。$R$ 为奇数时，奇偶性变 $R$ 次，而每变 $2$ 次相当于没变，这样，$x+y$ 总共相当于变 $1$ 次，相反了。无法回到原始奇偶性，无法形成环。

对于第二条，可以发现每经过一次蓝色棋子，$x$ 奇偶性相反。$B$ 为奇数时，且无红色棋子改变 $x$ 奇偶性，导致奇偶性变 $B$ 次，而每变 $2$ 次相当于没变，这样，$x$ 总共相当于变 $1$ 次，相反了。无法回到原始奇偶性，无法形成环。

## 构造方案
![](https://cdn.luogu.com.cn/upload/image_hosting/s9vadzes.png)

~~图有点丑。~~

当 $B$ 为偶数时，使用左图方案，下面，右上方可无限延伸。

当 $B$ 为奇数时，使用右图方案，左边，右上方可无限延伸。

---

### 题解 7：题解：AT_arc195_c [ARC195C] Hamiltonian Pieces

- 作者：niu_zh（UID 731149）
- 发布时间：2025-04-18 22:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xggkg8gl

#### 思路

首先考虑无解的情况

1. 当 $R$ 是奇数时无解。证明：想回到初始点必需在坐标轴上走偶数步，蓝色会走两步，红色只会走一步，所以红色不能有奇数个。
2. 当 $R=0$ 并 $B$ 是奇数。证明：想回到初始点 $x$ 坐标的奇偶性必需相同，每经过一个蓝色 $x$ 坐标的奇偶性会变化，所以在没有红色的情况下不能有奇数个蓝色。

而其他形况都可以用一个红长方形和蓝斜长方形方式构造：

当 $B$ 是偶数时：

![](https://cdn.luogu.com.cn/upload/image_hosting/ntbq5ehg.png?x-oss-process=image/resize,m_lfit,h_240,w_500)

当 $B$ 是奇数时：

![](https://cdn.luogu.com.cn/upload/image_hosting/vl017oyg.png?x-oss-process=image/resize,m_lfit,h_240,w_500)

都是红色向右扩展，蓝色向右上扩展。顺序直接绕一圈即可。

#### 代码


```cpp
/*
 * @FilePath: test.cpp
 * @Author: niu-zh
 */
#include<bits/stdc++.h>
using namespace std;
int main()
{
	int T;
	cin>>T;
	while(T--)
	{
		int r,b;
		cin>>r>>b;
		if(r%2||(!r&&b%2))
		{
			cout<<"No\n";
			continue;
		}
		cout<<"Yes\n";
		if(r==0&&b==0)
		{
			continue;
		}
		else if(r==0)
		{
			int x=3,y=3;
			for(int i=1;i<=b/2;i++)
			{
				cout<<"B "<<x<<" "<<y<<'\n';
				x++;
				y++;
			}
			x--;
			y--;
			x--;
			y++;
			for(int i=1;i<=b/2;i++)
			{
				cout<<"B "<<x<<" "<<y<<'\n';
				x--;
				y--;
			}
			continue;
		}
		else if(b==0)
		{
			int x=2,y=2;
			for(int i=1;i<=r/2;i++)
			{
				cout<<"R "<<x<<" "<<y<<'\n';
				x++;
			}
			y++;
			x--;
			for(int i=1;i<=r/2;i++)
			{
				cout<<"R "<<x<<" "<<y<<'\n';
				x--;
			}
			continue;
		}
		if(b%2)
		{
			int x=1,y=1;
			for(int i=1;i<=r/2;i++)
			{
				cout<<"R "<<x<<" "<<y<<'\n';
				x++;
			}
			cout<<"B "<<x<<" "<<y<<'\n';
			for(int i=1;i<=b/2;i++)
			{
				cout<<"B "<<++x<<" "<<++y<<'\n';
			}
			x--;
			y++;
			for(int i=1;i<=b/2;i++)
			{
				cout<<"B "<<x<<" "<<y<<'\n';
				x--;
				y--;
			}
			for(int i=1;i<=r/2;i++)
			{
				cout<<"R "<<x<<" "<<y<<'\n';
				x--;
			}
		}
		else
		{
			int x=1,y=2;
			for(int i=1;i<=r/2;i++)
			{
				cout<<"R "<<x<<" "<<y<<'\n';
				x++;
			}
			x--;
			y++;
			for(int i=1;i<=b/2;i++)
			{
				cout<<"B "<<x<<" "<<y<<'\n';
				x++;
				y++;
			}
			x--;
			y--;
			x++;
			y--;
			for(int i=1;i<=b/2;i++)
			{
				cout<<"B "<<x<<" "<<y<<'\n';
				x--;
				y--;
			}
			for(int i=1;i<=r/2;i++)
			{
				cout<<"R "<<x<<" "<<y<<'\n';
				x--;
			}
		}
	}
	return 0;
}
```

---

### 题解 8：题解：AT_arc195_c [ARC195C] Hamiltonian Pieces

- 作者：ran_qwq（UID 743048）
- 发布时间：2025-04-05 19:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/p2i8um57

无解情况有两种：

1. $r$ 是奇数。红色方格能改变 $x+y$ 的奇偶性，蓝色方格不能。如果 $r$ 是奇数，意味着需要改变奇数次 $x+y$ 的奇偶性，不能回到原点。
2. $r=0$ 且 $b$ 是奇数。相当于只考虑与初始点 $x+y$ 奇偶性相同的点，类似第一种情况，不能回到原点。

可以通过构造证明其它情况有解。

1. $r=0$ 且 $b$ 是偶数。可以这么构造，即左下开始往右上走 $\dfrac b2$ 步开始掉头，往左下走回来，注意掉头需要间距（起点是最下面的 `B`）：

```plain
..B.
.B.B
B.B.
.B..
```

2. $r\ne0$ 且 $b$ 是偶数。可以这么构造，即从左下开始往右上走 $\dfrac b2$ 步，再往右走 $\dfrac r2$ 步，再掉头往左走 $\dfrac r2$ 步，最后往左下走回来，注意掉头需要间距（起点是最下面的 `B`）：

```plain
...BR
..BRR
.BB..
RB...
B....
```

3. $r\ne0$ 且 $b$ 是奇数。和第二种情况大同小异，只是往左下走回来的时候多走一格（起点是最下面的 `B`）：

```plain
....BR
...BRR
..BB..
.BB...
RB....
```

```cpp
void QwQ() {
//	int r=rand()&15,b=rand()&15; r++,b++,wr(r," "),wr(b,"\n");
	int r=rd(),b=rd();
	if(r&1) return puts("No"),void();
	if(!r) {
		if(b&1) return puts("No"),void();
		puts("Yes");
		for(int i=1;i<=b/2;i++) pc('B'),pc(' '),wr(i+1," "),wr(i+1,"\n");
		for(int i=b/2;i;i--) pc('B'),pc(' '),wr(i," "),wr(i+2,"\n");
	} else if(!(b&1)) {
		puts("Yes");
		for(int i=1;i<=b/2;i++) pc('B'),pc(' '),wr(i+1," "),wr(i+1,"\n");
		for(int i=1;i<=r/2;i++) pc('R'),pc(' '),wr(b/2+i+1," "),wr(b/2+2,"\n");
		for(int i=r/2;i>1;i--) pc('R'),pc(' '),wr(b/2+i+1," "),wr(b/2+3,"\n");
		for(int i=b/2;i;i--) pc('B'),pc(' '),wr(i+2," "),wr(i+3,"\n");
		pc('R'),pc(' '),wr(2," "),wr(3,"\n");
	} else {
		puts("Yes");
		for(int i=1;i<=b/2;i++) pc('B'),pc(' '),wr(i+1," "),wr(i+1,"\n");
		for(int i=1;i<=r/2;i++) pc('R'),pc(' '),wr(b/2+i+1," "),wr(b/2+2,"\n");
		for(int i=r/2;i>1;i--) pc('R'),pc(' '),wr(b/2+i+1," "),wr(b/2+3,"\n");
		for(int i=b/2+1;i;i--) pc('B'),pc(' '),wr(i+1," "),wr(i+2,"\n");
		pc('R'),pc(' '),wr(1," "),wr(2,"\n");
	}
}
```

这里附上 [checker](https://www.luogu.me/paste/p1sc8gkl#)，注意需要向 checker 完整输入数据组数、输入的 $r$ 和 $b$、是否有解及构造方案。

---

