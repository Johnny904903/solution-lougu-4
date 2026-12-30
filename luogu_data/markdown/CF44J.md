# CF44J Triminoes

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF44J

## 题目描述

给出一个$n \times m$的棋盘，棋盘用黑白两色染色（染色规则与国际象棋棋盘相同），其上某些格子被挖掉了，问能否使用$1 \times 3$和$3 \times 1$的矩形不重不漏地覆盖没有挖空的棋盘部分。

注意：矩形放置的中间的格子必须要是黑色

## 输入格式

第一行两个正整数$n,m(1 \leq n,m \leq 1000)$

接下来$n$行每行一个长度为$m$的字符串表示棋盘。字符为$'\ .\ '$表示这一个格子被挖空了，为$w$或$b$表示这个格子没有被挖空，颜色为白色或黑色。

## 输出格式

如果不存在方案，输出一行$NO$，否则输出一行$YES$后输出一个$n \times m$的矩阵，表示覆盖方案。原棋盘中的挖空部分仍然输出$'\ .\ '$，未被挖空的部分需要用$a,b,c,d$其中之一代替，输出中三个连续的$a,b,c,d$表示一个$1 \times 3$或$3 \times 1$的矩形

## 样例

### 样例输入 #1

```text
6 10
.w.wbw.wbw
wbwbw.w.w.
bw.wbwbwbw
w.wbw.wbwb
...wbw.w.w
..wbw.wbw.
```

### 样例输出 #1

```text
YES
.a.aaa.ccc
baccc.c.a.
ba.dddcbab
b.aaa.cbab
...bbb.b.b
..ccc.ddd.
```

### 样例输入 #2

```text
2 2
wb
bw
```

### 样例输出 #2

```text
NO
```

### 样例输入 #3

```text
1 3
wbw
```

### 样例输出 #3

```text
YES
bbb
```

### 样例输入 #4

```text
1 3
...
```

### 样例输出 #4

```text
YES
...
```

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：CF44J  Triminoes  题解

- 作者：有趣的问题（UID 342873）
- 发布时间：2022-10-27 10:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s0r5x61z

翻译很清晰，题意就不赘述了。

### 解题思路

这题很关键的一点，就是要抓住**放置在中间的格子必须是黑色**这一要求。

考虑从左到右，从上到下一次遍历每一个点。

对于遍历到的最左上的，没被挖掉的，还没有放置骨牌的点，如果它是黑色，那我们无论如何都不可能满足题意了，直接判无解。如果它是白色的，那么就有横着放和竖着放两种放法。如果能横着放的话，我们一定选择横着放，否则它右边那个白色的位置就没有骨牌能覆盖到了。所以这题直接贪心放就可以了。

另外要求相邻的骨牌字母不同，我们只用比较一个骨牌四周的颜色就可以了。根据著名的四色定理，用四个字母是足够输出了~~（有兴趣的话可以自己证明一下）~~。

### 丑陋的代码

因为实在是太丑了，放一下solve函数：

```
bool solve(){
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++){
			if(tu[i][j]=='.')continue;
			if(used[i][j])continue;
			if(tu[i][j]=='b')return 0;
			if(tu[i][j+1]=='b'&&!used[i][j+1]){
				if(tu[i][j+2]!='w'||used[i][j+2])return 0;
				used[i][j+1]=used[i][j+2]=1;
				cl[i][j]='a';
				int x=i,y=j;
				for(int k=1;k<=3;k++){
					if(cl[x][y-1]==cl[x][y])cl[x][y]++;
					if(cl[x-1][y]==cl[x][y])cl[x][y]++;
					if(cl[x-1][y+1]==cl[x][y])cl[x][y]++;
					if(cl[x-1][y+2]==cl[x][y])cl[x][y]++;
					if(cl[x][y+3]==cl[x][y])cl[x][y]++;
					if(cl[x+1][y]==cl[x][y])cl[x][y]++;
					if(cl[x+1][y+1]==cl[x][y])cl[x][y]++;
					if(cl[x+1][y+2]==cl[x][y])cl[x][y]++;
				}
				cl[x][y+1]=cl[x][y+2]=cl[x][y];
			}
			else{
				if(tu[i+1][j]!='b'||used[i+1][j]||tu[i+2][j]!='w'||used[i+2][j])return 0;
				used[i+1][j]=used[i+2][j]=1;
				int x=i,y=j;
				cl[x][y]='a';
				for(int i=1;i<=3;i++){
					if(cl[x][y-1]==cl[x][y])cl[x][y]++;
					if(cl[x-1][y]==cl[x][y])cl[x][y]++;
					if(cl[x+1][y-1]==cl[x][y])cl[x][y]++;
					if(cl[x+2][y-1]==cl[x][y])cl[x][y]++;	
					if(cl[x][y+1]==cl[x][y])cl[x][y]++;
					if(cl[x+3][y]==cl[x][y])cl[x][y]++;
					if(cl[x+1][y+1]==cl[x][y])cl[x][y]++;
					if(cl[x+2][y+1]==cl[x][y])cl[x][y]++;
				}
				cl[x+1][y]=cl[x+2][y]=cl[x][y];
			}
		}
	}
	return 1;
}
```

---

